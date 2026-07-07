API文档
https://dev.maxmind.com/geoip/docs/web-services/#geoip-insights

IP 信息获取接口
https://geoip.maxmind.com/geoip/v2.1/insights/{ip_address}

Response
https://dev.maxmind.com/geoip/docs/web-services/responses/
正常IP：2409:40d5:107e:3625:c4da:23aa:58d7:42b3
{
    "city": {
        "confidence": 40,
        "geoname_id": 1255634,
        "names": {
            "de": "Srinagar",
            "en": "Srinagar",
            "fr": "Srinagar",
            "ja": "シュリーナガル",
            "pt-BR": "Srinagar",
            "ru": "Шринагар",
            "zh-CN": "斯利那加"
        }
    },
    "continent": {
        "code": "AS",
        "geoname_id": 6255147,
        "names": {
            "de": "Asien",
            "en": "Asia",
            "es": "Asia",
            "fr": "Asie",
            "ja": "アジア",
            "pt-BR": "Ásia",
            "ru": "Азия",
            "zh-CN": "亚洲"
        }
    },
    "country": {
        "confidence": 99,
        "iso_code": "IN",
        "geoname_id": 1269750,
        "names": {
            "zh-CN": "印度",
            "de": "Indien",
            "en": "India",
            "es": "India",
            "fr": "Inde",
            "ja": "インド",
            "pt-BR": "Índia",
            "ru": "Индия"
        }
    },
    "location": {
        "accuracy_radius": 50,
        "latitude": 34.085,
        "longitude": 74.806,
        "time_zone": "Asia/Kolkata"
    },
    "maxmind": {
        "queries_remaining": 12493
    },
    "postal": {
        "confidence": 20,
        "code": "190002"
    },
    "registered_country": {
        "iso_code": "IN",
        "geoname_id": 1269750,
        "names": {
            "ja": "インド",
            "pt-BR": "Índia",
            "ru": "Индия",
            "zh-CN": "印度",
            "de": "Indien",
            "en": "India",
            "es": "India",
            "fr": "Inde"
        }
    },
    "subdivisions": [
        {
            "confidence": 70,
            "iso_code": "JK",
            "geoname_id": 1269320,
            "names": {
                "en": "Jammu and Kashmir",
                "fr": "Jammu-et-Cachemire"
            }
        }
    ],
    "traits": {
        "static_ip_score": 26.6,
        "user_type": "residential",
        "autonomous_system_number": 55836,
        "autonomous_system_organization": "Reliance Jio Infocomm Limited",
        "connection_type": "Cable/DSL",
        "isp": "Jio",
        "organization": "Jio",
        "ip_address": "2409:40d5:107e:3625:c4da:23aa:58d7:42b3",
        "network": "2409:40d5:107e::/49"
    }
}
使用VPN IP
{
    "anonymizer": {
        "is_anonymous": true,
        "is_hosting_provider": true
    },
    "city": {
        "confidence": 50,
        "geoname_id": 1880252,
        "names": {
            "zh-CN": "新加坡",
            "de": "Singapur",
            "en": "Singapore",
            "es": "Singapur",
            "fr": "Singapour",
            "ja": "シンガポール",
            "pt-BR": "Singapura",
            "ru": "Сингапур"
        }
    },
    "continent": {
        "code": "AS",
        "geoname_id": 6255147,
        "names": {
            "pt-BR": "Ásia",
            "ru": "Азия",
            "zh-CN": "亚洲",
            "de": "Asien",
            "en": "Asia",
            "es": "Asia",
            "fr": "Asie",
            "ja": "アジア"
        }
    },
    "country": {
        "confidence": 99,
        "iso_code": "SG",
        "geoname_id": 1880251,
        "names": {
            "de": "Singapur",
            "en": "Singapore",
            "es": "Singapur",
            "fr": "Singapour",
            "ja": "シンガポール",
            "pt-BR": "Singapura",
            "ru": "Сингапур",
            "zh-CN": "新加坡"
        }
    },
    "location": {
        "accuracy_radius": 20,
        "latitude": 1.2872,
        "longitude": 103.8507,
        "time_zone": "Asia/Singapore"
    },
    "maxmind": {
        "queries_remaining": 12489
    },
    "postal": {
        "confidence": 20,
        "code": "17"
    },
    "registered_country": {
        "iso_code": "AU",
        "geoname_id": 2077456,
        "names": {
            "ja": "オーストラリア",
            "pt-BR": "Austrália",
            "ru": "Австралия",
            "zh-CN": "澳大利亚",
            "de": "Australien",
            "en": "Australia",
            "es": "Australia",
            "fr": "Australie"
        }
    },
    "traits": {
        "ip_risk_snapshot": 2.75,
        "is_anonymous": true,
        "is_hosting_provider": true,
        "user_count": 3,
        "user_type": "hosting",
        "autonomous_system_number": 38136,
        "autonomous_system_organization": "Akari Networks",
        "connection_type": "Corporate",
        "isp": "Akari Networks",
        "organization": "Akari Networks",
        "ip_address": "188.253.124.94",
        "network": "188.253.124.94/32"
    }
}
connection_type:
- Cable/DSL
- Cellular
- Corporate
- Satellite
[图片]
user_type:
- business
- cafe
- cellular
- college
- consumer_privacy_network
- content_delivery_network
- government
- hosting
- library
- military
- residential
- router
- school
- search_engine_spider
- traveler
[图片]
[图片]

Example
user_type + connection_type
cellular + Cellular
residential + Cable/DSL
consumer_privacy_network + Cable/DSL
college + Cable/DSL
business + Corporate
residential + Satellite
hosting + Corporate （VPN）
traveler + Corporate
