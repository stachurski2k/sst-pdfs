from fastapi import FastAPI, Request
from fastapi.responses import Response
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from weasyprint import HTML
from datetime import date

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

class PdfRequest(BaseModel):
    title: str = "Default Report Title"
    name: str = "Guest"
    data: list[str] = ["Item 1", "Item 2", "Item 3"]
    include_image: bool = False

@app.post("/generate-pdf")
async def generate_pdf(request_data: PdfRequest):
    context = {
        "title": request_data.title,
        "name": request_data.name,
        "data": request_data.data,
        "generation_date": date.today().strftime("%Y-%m-%d"),
        "image_url": "" # Placeholder, will be set if include_image is True
    }

    if request_data.include_image:
        # Assuming a default image named 'example.png' in the static folder
        context["image_url"] = "/home/staszek/Projects/Work/sst-pdfs/pdfs-api/static/example.jpg" # This URL needs to be accessible by WeasyPrint

    # Render the HTML template with the provided context
    html_content = templates.get_template("report.html").render(context)

    # Generate PDF from HTML content
    pdf = HTML(string=html_content, base_url="./").write_pdf()

    return Response(content=pdf, media_type="application/pdf", headers={
        "Content-Disposition": "attachment; filename=report.pdf"
    })

@app.get("/")
async def read_root():
    return {"message": "Welcome to the PDF Generator API. Use /generate-pdf to create a PDF."}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)