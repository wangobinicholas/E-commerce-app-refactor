from services import OrderService, InventoryException

class OrderAPIController:
    def __init__(self, order_service: OrderService):
        self.order_service = order_service

    def handle_create_order(self, request_payload: dict) -> dict:
        """
        Mock presentation layer endpoint.
        Receives raw JSON/dict and returns an HTTP-like response.
        """
        # Input validation
        if "order_id" not in request_payload or "user_id" not in request_payload or "product_ids" not in request_payload:
            return {"status": 400, "error": "Missing required fields"}
            
        if not isinstance(request_payload["product_ids"], list):
            return {"status": 400, "error": "product_ids must be a list"}

        # Route to service
        try:
            order = self.order_service.create_order(
                order_id=request_payload["order_id"],
                user_id=request_payload["user_id"],
                product_ids=request_payload["product_ids"],
                discount_code=request_payload.get("discount_code")
            )
            return {"status": 201, "data": {"order_id": order.id, "total": order.total_price, "status": order.status}}
        except ValueError as e:
            return {"status": 404, "error": str(e)}
        except InventoryException as e:
            return {"status": 409, "error": str(e)}
        except Exception as e:
            return {"status": 500, "error": "Internal server error"}
