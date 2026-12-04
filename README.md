# devtool-py-security-headers-grader — HTTP Security Headers & CORS Misconfiguration Grader (A+ to F)

> Evaluates HTTP response headers for HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, and dangerous wildcard CORS + credentials combinations.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Evaluates HTTP response headers for HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, and dangerous wildcard CORS + credentials combinations.

**AR (مدقق ومُقيّم ترويسات الأمان HTTP وإعدادات CORS):** يفحص ترويسات استجابة السيرفر الأمنية وإعدادات CORS الخاطئة ويمنح تقييماً دقيقاً من A+ إلى F.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-security-headers-grader.git
cd devtool-py-security-headers-grader
python core.py --headers-json '{"X-Content-Type-Options": "nosniff"}'
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-security-headers-grader)
