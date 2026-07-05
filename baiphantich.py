from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_dict = {
    1: {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
}

class PaymentPublic(BaseModel):
    payment_status: str
    method: str

@app.get(
    "/orders/{order_id}/payment",
    response_model=PaymentPublic,
    status_code=status.HTTP_200_OK
)
async def get_order_payment(order_id: int):
    try:
        if order_id not in orders_dict:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Đơn hàng không tồn tại trong hệ thống"
            )

        order_data = orders_dict[order_id]

        payment_info = {
            "payment_status": str(order_data["payment_status"]),
            "method": str(order_data["method"])
        }

        return payment_info

    except HTTPException as http_exc:
        raise http_exc

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi nội bộ hệ thống, vui lòng thử lại sau"
        )