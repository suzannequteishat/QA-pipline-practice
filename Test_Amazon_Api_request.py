API test for email  login site
import requests

URL = "https://unagi.amazon.com/1/events/com.amazon.csm.nexusclient.prod"


def test_post_event():
    payload = {
        "cs": {
            "dct": {
                "#0": "domains",
                "#1": "www.amazon.com",
                "#2": "m.media-amazon.com",
                "#3": "fls-na.amazon.com",
                "#4": "unagi-na.amazon.com",
                "#5": "unagi.amazon.com",
                "#6": "images-na.ssl-images-amazon.com",
                "#7": "pageType",
                "#8": "Gateway",
                "#9": "subPageType",
                "#10": "desktop",
                "#11": "pageTypeId",
                "#12": "producerId",
                "#13": "schemaId",
                "#14": "csm.CrossOriginDomains.2",
                "#15": "timestamp",
                "#16": "messageId",
                "#17": "sessionId",
                "#18": "136-8625800-4743440",
                "#19": "requestId",
                "#20": "VS82QCTF6H4JNJ9AEWF6",
                "#21": "obfuscatedMarketplaceId",
                "#22": "ATVPDKIKX0DER",
            }
        },
        "events": [
            {
                "data": {
                    "#0": {"#1": 9, "#2": 63, "#3": 6, "#4": 1, "#5": 8, "#6": 1},
                    "#7": "#8",
                    "#9": "#10",
                    "#11": "#10",
                    "#12": "csm",
                    "#13": "#14",
                    "#15": "2026-12-23T12:25:14.681Z",
                    "#16": "VS82QCTF6H4JNJ9AEWF6-1798028714681-9708034008",
                    "#17": "#18",
                    "#19": "#20",
                    "#21": "#22",
                }
            }
        ],
    }
    headers = {
        "Content-Type": "application/json",
    }

    response = requests.post(URL, json=payload, headers=headers, timeout=10)

    assert response.status_code in (200, 202, 204), (
        f"Unexpected status {response.status_code}: {response.text}"
    )
