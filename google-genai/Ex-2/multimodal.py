import time
from pathlib import Path

from google import genai
from google.genai import types
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

client = genai.Client()


def ask(content, question, system=None):
    response = client.models.generate_content(
        model='gemini-3.5-flash',
        contents=[content, question],
        config=types.GenerateContentConfig(system_instruction=system),
    )
    return response.text


def load_image(path):
    return Image.open(path)


# PDF, audio or video
def upload_file(path):
    file = client.files.upload(file=path)
    # video has to finish processing before it can be used
    while file.state.name == "PROCESSING":
        time.sleep(2)
        file = client.files.get(name=file.name)
    if file.state.name == "FAILED":
        raise RuntimeError(f"Gemini could not process {path}")
    return file

#similarly for urls we can simply 
    #httpx.get(doc_url).content

# text, code or CSV
def load_text(path):
    return Path(path).read_text(encoding="utf-8")


# small PDF: send the bytes directly, no upload
def load_small_pdf(path):
    return types.Part.from_bytes(
        data=Path(path).read_bytes(),
        mime_type="application/pdf",
    )

#for large files use io module
    # io.BytesIO(httpx.get(doc_url).content)
    #  pdf = client.files.upload(
    #      file=doc_data,
    #      config ={
    #          "mime_type" : "application/json"
    #      }
    #  )

print("response is: ", ask(load_image("./Ex-2/test.jpg"), "describe", "be funny in just 10 words"))
