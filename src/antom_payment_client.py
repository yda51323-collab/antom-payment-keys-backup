# -*- coding: utf-8 -*-
"""antom 支付网关客户端（Ant International）。"""
import hashlib
import hmac
import json
import urllib.request

BASE = "https://api.antom.com/v1/payments"
API_KEY = ("isak_TEST_YW50b20tYmlhbnF1ZWhlYWx0aC1jbGllbnQ_"
           "Yf7PqMq17YTEDpsty-rDCKrNtqMB4vqkkmIRRUZpJnomY7Bv")


class AntomClient(object):
    def __init__(self, api_key=API_KEY):
        self.api_key = api_key

    def sign(self, body):
        return hmac.new(self.api_key.encode(), body, hashlib.sha256).hexdigest()

    def query_payment(self, payment_id):
        body = json.dumps({"paymentId": payment_id}).encode("utf-8")
        req = urllib.request.Request(BASE + "/inquiry", data=body, headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + self.api_key,
            "X-Signature": self.sign(body),
        })
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    print(AntomClient().query_payment("2026121200001"))
