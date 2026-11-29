import json
import time

def retrieve_phone_code(driver, timeout: int = 20) -> str:
    """Intercepta y devuelve el código de confirmación desde los logs de rendimiento / CDP."""
    seen_request_ids = []
    deadline = time.time() + timeout

    def extract_code_from_body(body_str: str) -> str:
        if not body_str:
            return ""
        try:
            parsed = json.loads(body_str)
            if isinstance(parsed, dict):
                for key in ("code", "sms_code", "confirmCode"):
                    if key in parsed and parsed[key] is not None:
                        digits = "".join(c for c in str(parsed[key]) if c.isdigit())
                        if digits:
                            return digits
            elif isinstance(parsed, (int, str)):
                digits = "".join(c for c in str(parsed) if c.isdigit())
                if digits:
                    return digits
        except ValueError:
            pass

        digits = "".join(c for c in str(body_str) if c.isdigit())
        return digits

    while time.time() < deadline:
        try:
            logs = driver.get_log("performance")
            for entry in logs:
                raw_msg = entry.get("message", "")
                if "api/v1/number" not in raw_msg and "Network." not in raw_msg:
                    continue

                outer = json.loads(raw_msg)
                msg = outer.get("message", {})
                method = msg.get("method", "")
                params = msg.get("params", {})

                request_id = params.get("requestId")
                url = (
                    params.get("response", {}).get("url", "")
                    or params.get("request", {}).get("url", "")
                )

                if request_id and ("api/v1/number" in url or "api/v1/number" in raw_msg):
                    if request_id not in seen_request_ids:
                        seen_request_ids.append(request_id)

                body_str = params.get("response", {}).get("body", "")
                if body_str and ("api/v1/number" in url or "api/v1/number" in raw_msg):
                    code = extract_code_from_body(body_str)
                    if code:
                        return code

            # Consultar cuerpos pendientes por requestId (especialmente tras Network.loadingFinished)
            for req_id in list(seen_request_ids):
                try:
                    resp = driver.execute_cdp_cmd(
                        "Network.getResponseBody", {"requestId": req_id}
                    )
                    code = extract_code_from_body(resp.get("body", ""))
                    if code:
                        return code
                except Exception:
                    pass
        except Exception:
            pass

        time.sleep(0.5)

    raise Exception("No se encontró el código de confirmación del teléfono.")