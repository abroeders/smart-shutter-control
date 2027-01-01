<!-- source: a0b4bfb5f3ce -->
# 설치 {#installation}

## 요구 사항 {#requirements}

- Home Assistant 2026.3 이상.
- **위치를 설정할 수 있는** `cover` 엔티티로 된 롤러 셔터(예: Z-Wave, Zigbee, Shelly 셔터 모듈). 이 통합
  구성요소는 하드웨어와 직접 통신하지 않고, 이러한 커버를 움직입니다.
- 실외 온도 센서.
- 권장: 태양이 실제로 비치는지 판단하는 데 쓰는 PV 발전량 센서나 실외 조도 센서(lux) 하나 이상(둘 중
  한 종류만 사용하며 둘을 함께 쓸 수는 없습니다. [설정](configuration.md) 참고), 풍속 또는 돌풍 센서(폭풍),
  그리고 각 셔터 모듈의 전력 센서(보정 및 수동 조작 감지). 선택적으로 창문에 다는 조도 센서도 쓸 수
  있으며, 이 센서는 해당 셔터에 대해서만 맑은지 여부를 결정합니다.

## Marketplace에서 설치 (Home Assistant 2026.11 이상) {#install-from-the-marketplace-home-assistant-202611-and-later}

Smart Shutter Control은 Marketplace의 자체 카탈로그에 있습니다.

1. *설정 → Marketplace*에서 **Smart Shutter Control**을 검색합니다.
2. 열어서 **설치**를 선택하고 버전을 확인한 다음 **설치**를 선택합니다.
3. Home Assistant를 재시작합니다.

Marketplace를 사용하려면 GitHub 계정을 연결해야 합니다(처음 사용할 때 요청합니다).

## HACS로 설치 (Home Assistant 2026.3 ~ 2026.10) {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS에서 **Smart Shutter Control**(카테고리 *통합 구성요소*)을 검색하고 *다운로드*합니다.
2. Home Assistant를 재시작합니다.

수동 설치: `custom_components/smart_shutter_control`을 `config/custom_components/`에 복사하고
재시작합니다.

## 기본 컨트롤러 추가 {#add-the-base-controller}

*설정 → 기기 및 서비스 → 통합 구성요소 추가 → Smart Shutter Control.*

![통합 구성요소 추가 검색에 표시된 Smart Shutter Control](images/ha-install-search.png)

1. **이름**, 예: *집*.

    ![기본 컨트롤러 이름 정하기](images/ha-install-name.png)

2. **소스**([설정](configuration.md#sources) 참고): 실외 온도(필수), 날씨, 풍속 센서와 돌풍 센서, 그리고
   햇빛 소스. 햇빛 소스는 *PV 발전량*(PV 발전량 센서, PV 최대 출력), *조도 센서(lux)*(조도 센서, 맑음
   기준) 또는 *없음* 중에서 고릅니다. 두 번째 페이지에는 선택한 햇빛 소스의 필드만 표시됩니다.

    ![기본 컨트롤러 소스 양식](images/ha-install-sources.png)

기본 컨트롤러는 독립된 기기입니다. 모든 셔터가 공유하는 설정을 보관합니다.

## 셔터 추가 {#add-the-shutters}

통합 구성요소 페이지에서 **셔터 또는 블라인드 추가**를 선택합니다(셔터마다 한 번씩).

![셔터 또는 블라인드 추가 양식](images/ha-install-shutter.png)

1. **셔터**: 이미 있는 커버 엔티티이며, 위치 설정을 지원해야 합니다. 커버 하나에 컨트롤러는 하나만 둘
   수 있습니다.
2. **창문 방향**(도 단위): 0 = 북, 90 = 동, 180 = 남, 270 = 서. 나침반 앱을 유리에 대고 바깥쪽을 향하게
   들면 몇 도 이내의 오차로 알 수 있습니다. 남서쪽을 향한 창문은 225°이고, 남쪽에서 약간 서쪽으로 치우친
   창문은 200°입니다(더 많은 예는 [설정](configuration.md#window-direction-tilt-and-sun-elevations) 참고).
3. 나머지 필드에는 적절한 기본값이 있습니다. [설정](configuration.md#a-shutter)을 참고하세요.

각 셔터는 기본 컨트롤러 아래의 기기가 되며, 새 커버 엔티티를 포함한 자체 엔티티를 갖습니다. 대시보드와
자동화에는 이 엔티티를 사용하세요. 이 엔티티는 실제(보정된) 위치를 표시하고 받으며, 여기에 내린 명령은
즉시 수동 조작으로 간주됩니다. 벽 스위치나 모듈 자체 앱으로 움직인 경우도 인식됩니다.

## 그다음 {#then}

- 위치가 실제 위치가 되도록 각 셔터를 [보정](calibration.md)하세요.
- [기본 일정](configuration.md#schedule)(아침 및 저녁 시각)을 확인하세요.
- 대시보드에 [카드](card.md)를 추가하세요.
- 이미 이 셔터들을 움직이는 자동화가 있다면 끄세요. 그렇지 않으면 서로 충돌합니다. 셔터를 하나씩
  옮겨 가는 중인가요? 자동화가 아직 움직이는 셔터는 *자동 제어*를 끄세요.
- **학습 기간**이 있습니다. 처음 몇 주 동안 통합 구성요소는 맑은 하늘에서 PV 패널이나 조도 센서에 햇빛이
  얼마나 들어오는지 학습합니다([학습](how-it-works.md#learning-the-first-weeks) 참고). 그때까지는 *PV
  최대 출력*과 날씨로 추정하므로 패널의 최대 출력을 정확히 입력하세요.

## 업데이트 및 제거 {#update-and-remove}

- 업데이트: Marketplace(또는 HACS)가 *설정 → 업데이트*에 새 버전을 표시합니다. 설치한 후
  재시작하세요. 업데이트 후에는 새 카드가 사용되도록 브라우저를 새로 고치세요.
- 제거: *설정 → 기기 및 서비스 → Smart Shutter Control → ⋮ → 삭제*. 커버는 그대로 남습니다.
