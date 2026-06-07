from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from models import PromptRequest
from llm_parser import parse_prompt
from cad_generator import generate_cad
from fastapi.staticfiles import StaticFiles

import logging
import os

# LOGGER CONFIG

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="LLM Driven CAD Generation API",
    description="Generate CAD models from natural language prompts",
    version="1.0.0"
)

# ENABLE CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# GENERATE CAD API

@app.post("/generate-cad")
def generate(prompt_request: PromptRequest):

    try:

        user_prompt = prompt_request.prompt
        logger.info(f"User Prompt: {user_prompt}")  

        # Extract parameters using LLM

        params = parse_prompt(user_prompt)
        logger.info(f"Extracted Parameters: {params}")

        # Generate CAD model and save STL + script

        result = generate_cad(params)
        stl_file = result["stl_path"]
        script_file = result["script_path"]

        logger.info("CAD Generation Successful")

        return {
            "success": True,
            "message": "CAD model generated successfully",
            "parameters": params,
            "files": {
                "stl_file": os.path.basename(stl_file),
                "cad_script": os.path.basename(script_file),
    }
}

    except Exception as e:
        logger.error(str(e))
        return {
            "success": False,
            "error": str(e)
        }

# DOWNLOAD STL FILE

@app.get("/download/stl")
def download_stl(path: str):

    if not os.path.exists(path):
        return {
            "success": False,
            "error": "STL file not found"
        }

    return FileResponse(
        path=path,
        media_type="application/octet-stream",
        filename=os.path.basename(path)
    )

# DOWNLOAD GENERATED SCRIPT

@app.get("/download/script")
def download_script(path: str):

    if not os.path.exists(path):

        return {
            "success": False,
            "error": "Script file not found"
        }

    return FileResponse(
        path=path,
        media_type="application/octet-stream",
        filename=os.path.basename(path)
    )

app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")
app.mount("/scripts", StaticFiles(directory="generated_scripts"), name="scripts")