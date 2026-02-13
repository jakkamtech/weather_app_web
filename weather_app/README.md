# Weather Forecast FastAPI App

This is a simple FastAPI application with two endpoints:
- `/current-weather`: Returns current weather for given latitude and longitude.
- `/forecast`: Returns hourly temperature forecast for given latitude and longitude.

## Usage

1. Install dependencies:
   - fastapi
   - httpx
   - uvicorn
   - pytest

2. Run the app:
   ```bash
   uvicorn main:app --reload
   ```

3. Test endpoints:
   - `/current-weather?latitude=40.7128&longitude=-74.0060`
   - `/forecast?latitude=40.7128&longitude=-74.0060`

## Run tests

```bash
pytest test_main.py
```

## Free Weather API Used
- [Open-Meteo](https://open-meteo.com/)

## Notes
- Replace latitude and longitude with your location.
- The app is for demonstration and uses a free weather API.
