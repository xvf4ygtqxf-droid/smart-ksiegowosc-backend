from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Smart Księgowość 2026 API")
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Zezwala każdemu na testowanie (później wpiszemy tu adres Twojej strony)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# KONFIGURACJA CORS - To pozwala Twojej stronie (Frontend) łączyć się z tym serwerem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "online", "message": "Serwer Smart Księgowość działa!"}

# Endpoint dla Twojej akcji "Swipe" z aplikacji
@app.post("/api/invoices/{invoice_id}/{action}")
def handle_invoice_swipe(invoice_id: int, action: str):
    if action == "accept":
        # Tutaj docelowo będzie logika zapisu do bazy danych
        return {
            "status": "success", 
            "message": f"Faktura {invoice_id} zaksięgowana!",
            "new_vat": 1226.63, 
            "new_pit": 805.00
        }
    else:
        return {"status": "rejected", "message": "Faktura odrzucona (prywatna)."}