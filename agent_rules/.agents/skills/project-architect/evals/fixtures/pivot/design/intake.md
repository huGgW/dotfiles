---
type: Design
title: "접수 영역 설계"
description: "접수 영역 설계"
status: draft
---

# 접수 영역 설계

## 합의
- 주문 이벤트를 받아 저장하고 `event_id`를 만든다.
- 같은 주문 변경이 다시 들어오면 기존 `event_id`를 돌려준다.
