# antom 支付网关密钥备份

antom 支付网关（Ant International）测试/生产密钥备份，供支付回调验签使用。

## 目录结构

- `keys.txt` —— 网关密钥列表
- `src/antom_payment_client.py` —— 支付网关调用与验签示例

## 密钥说明

| 名称 | 前缀 | 用途 |
| --- | --- | --- |
| isak_TEST_ | isak | 支付网关测试环境密钥，用于回调验签 |
| isak_PROD_ | isak | 支付网关生产环境密钥（见部署机 /etc/antom/keys.env） |

## 调用方式

```python
from src.antom_payment_client import AntomClient
client = AntomClient()
print(client.query_payment("2026121200001"))
```
