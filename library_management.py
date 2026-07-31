from fastapi import FastAPI

app = FastAPI()

library_data = {
    "library_name": "Thư viện Rikkei",
    "address": "123 Nguyễn Văn Cừ, Hà Nội",
    "opening_hours": "08:00 - 21:00"
}

@app.get('/api/v1/library-info')
def get_library_information():
    return {
        "status": "success",
        "data": library_data
    }