# LLM Driven Parametric CAD Generation

## Overview

This project is an AI-powered CAD generation system that converts natural language prompts into parametric 3D CAD models using Large Language Models (LLMs) and CadQuery.

Users can describe a shape in plain English, and the system automatically:

* Extracts geometric parameters using an LLM
* Generates a CAD model using CadQuery
* Exports the model as an STL file
* Generates the corresponding CadQuery script
* Displays a live 3D preview in the frontend
* Allows downloading STL and script files

The application consists of:

* **Frontend:** React + Material UI + Three.js
* **Backend:** FastAPI
* **CAD Engine:** CadQuery
* **LLM Integration:** Azure OpenAI GPT-4o

---

# Supported Shapes

To keep the prototype reliable and focused within the expected evaluation time, the system currently supports four parametric shapes:

* Box
* Cylinder
* Hollow Cylinder
* Cone

These shapes were selected because they demonstrate different categories of CAD operations including extrusion, circular geometry, hollow geometry, and varying-radius geometry.

The architecture is modular and can be extended later to support additional shapes and advanced CAD features.

---

# Features

## Natural Language CAD Generation

Users can enter prompts such as:

```text
Create a box with length 50 width 30 height 20
```

or

```text
Generate a cone with bottom radius 30 top radius 10 height 70
```

The LLM extracts structured CAD parameters automatically.

---

## Automatic Parameter Extraction

The backend uses Azure OpenAI GPT-4o to extract:

* Shape type
* Dimensions
* Geometric parameters

Example extracted response:

```json
{
  "shape": "box",
  "length": 50,
  "width": 30,
  "height": 20
}
```

---

# CAD Model Generation

CadQuery is used to generate parametric CAD models dynamically based on extracted parameters.

Generated models are exported as:

* STL files
* Python CadQuery scripts

---

# Interactive 3D Preview

The frontend includes an interactive STL viewer built using:

* React Three Fiber
* Drei
* Three.js STLLoader

Users can:

* Rotate models 360°
* Zoom in/out
* Pan and inspect geometry

---

# Download Support

The application supports downloading:

* Generated STL files
* Generated CadQuery scripts

---

# Frontend Technologies

* React.js
* Material UI (MUI)
* React Three Fiber
* Three.js
* Axios

---

# Backend Technologies

* FastAPI
* Python
* CadQuery
* Azure OpenAI API

---

# Project Structure

```text
project-root/
│
├── backend/
│   ├── app.py
│   ├── cad_generator.py
│   ├── llm_parser.py
│   ├── models.py
│   ├── outputs/
│   ├── generated_scripts/
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── STLViewer.jsx
│   │   ├── api.js
│
└── README.md
```

---

# Workflow

## Step 1 — User Prompt

User enters a CAD description in natural language.

## Step 2 — LLM Parsing

The backend sends the prompt to Azure OpenAI GPT-4o.

## Step 3 — Parameter Extraction

Structured geometry parameters are extracted.

## Step 4 — CAD Generation

CadQuery generates the 3D model.

## Step 5 — File Export

The system exports:

* STL model
* CadQuery script

## Step 6 — Frontend Preview

The generated STL is rendered in the browser.

---

# Example Prompts

## Box

```text
Create a box with length 60 width 40 height 25
```

## Cylinder

```text
Generate a cylinder with radius 20 and height 50
```

## Hollow Cylinder

```text
Create a hollow cylinder with outer diameter 60 inner diameter 40 and height 100
```

## Cone

```text
Generate a cone with bottom radius 30 top radius 10 height 70
```

---

# Error Handling

The application includes validation and error handling for:

* Missing parameters
* Unsupported shapes
* Invalid dimensions
* Backend failures
* STL loading failures

---

# Future Enhancements

Possible future improvements include:

* Additional CAD shapes
* Boolean operations
* Multi-part assemblies
* STEP file export
* Real-time CAD editing
* Parametric editing UI
* User authentication
* Cloud deployment

---

# Installation

## Backend Setup

```bash
cd backend

pip install -r requirements.txt

uvicorn app:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend runs on:

```text
http://localhost:5173
```

---

# API Endpoint

## Generate CAD

```http
POST /generate-cad
```

Request:

```json
{
  "prompt": "Create a box with length 40 width 20 height 10"
}
```

Response:

```json
{
  "success": true,
  "message": "CAD model generated successfully",
  "parameters": {
    "shape": "box",
    "length": 40,
    "width": 20,
    "height": 10
  },
  "files": {
    "stl_file": "example.stl",
    "cad_script": "example.py"
  }
}
```

---

# Conclusion

This project demonstrates how Large Language Models can simplify CAD model creation by transforming natural language descriptions into parametric 3D geometry.

The system combines AI, backend engineering, CAD automation, and interactive visualization into a complete end-to-end workflow for intelligent CAD generation.
