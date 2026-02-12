# API Project

A Python API project using FastAPI.

## Setup

1. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the API:
   ```bash
   uvicorn main:app --reload
   ```

4. **Test the API with Swagger UI:**
   - Open **http://localhost:8000/docs** in your browser.
   - Click an endpoint → **Try it out** → **Execute** to send requests and see responses.

   Other URLs:
   - API base: http://localhost:8000
   - ReDoc: http://localhost:8000/redoc

## Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check endpoint
