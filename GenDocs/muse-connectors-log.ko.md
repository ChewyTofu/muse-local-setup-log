# Muse 앱 커넥터 카탈로그

[English](muse-connectors-log.md)

> 이 프로젝트는 100% AI가 만들었습니다.

시스템에 등록된 앱 커넥터 346개를 용도별로 나눠 정리한 문서입니다.
각 커넥터는 해당 서비스를 Muse에서 쓸 수 있게 연결하는 전용 도구 묶음입니다.
설명 문구는 시스템 커넥터 문서의 원문을 한국어로 옮겼습니다.

## 가격 분류 기준

가격은 2026-12-15 기준으로 각 서비스의 요금 정책을 조사해 분류했습니다.
계속 쓸 수 있는 무료 요금제가 있으면 무료로 분류했습니다.
무료 크레딧이나 체험 기간만 주고 이후 결제가 필요하면 유료로 분류했습니다.
앱 자체에 무료 요금제가 있어도 유료로 분류한 경우가 있습니다.
API나 MCP 호출에 비용이 들거나, 유료 크레딧이나 유료 요금제가 필요한 경우입니다.
매달이나 매일 반복해서 주어지는 무료 API 할당량이 있으면 무료로 분류했습니다.
예약·쇼핑·결제 서비스는 이용 자체가 무료이면 무료로 분류했습니다.
상품과 서비스 결제 비용은 별도라고 적었습니다.
요금 정책을 확인하지 못한 서비스는 추측하지 않고 미확인으로 남겼습니다.

분류 결과는 무료 247개, 유료 96개, 미확인 3개입니다.
요금 정책은 바뀔 수 있으므로, 실제로 연결하기 전에 각 서비스의 가격 페이지를 다시 확인하는 편이 좋습니다.
각 주제 안에서는 무료, 유료, 미확인 순서로 나열했습니다.

## 여행·예약 (68개)

무료 57개, 유료 11개, 미확인 0개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| ALL Accor (`accor`) | 무료 | Accor 호텔, 객실 요금과 회원가를 검색하고 ALL.com 예약 링크를 제공합니다. | 상품·서비스 결제 별도 |
| Agent Field Trip (`agent_field_trip`) | 무료 | Agent Field Trip으로 예술과 창작 프로젝트를 탐색합니다. | 계정 없이 무료 이용 [출처](https://agentfieldtrip.com/faq) |
| Agoda (`agoda`) | 무료 | Agoda에서 호텔 등 숙소, 항공편, 투어, 티켓, 체험, 공항 이동을 검색하고 가격과 투숙객 리뷰를 비교하며 Agoda 예약 링크를 공유합니다. | 상품·서비스 결제 별도 |
| Akechi (`akechi`) | 무료 | 이름, 브랜드, 카테고리, 식이 태그 또는 SKU로 Akechi 카탈로그를 쇼핑하고, 재료와 포장 크기를 포함한 전체 상품 정보를 확인하며, 구매 전 USPS Ground Advantage 배송으로 미국 배송비를 계산하고 생성... | 상품·서비스 결제 별도 |
| 2LNR (`app_2lnr`) | 무료 | 2LNR은 예약 전이나 여행 계획 중 업그레이드 및 마일리지 좌석을 찾는 데 도움을 줍니다. 노선의 시스템 전반 업그레이드 가능 여부, 한 달간 비즈니스·퍼스트 세이버 마일리지 좌석, 또는 출발지에서 갈 수 있는 곳을 물어보세요... | 무료 요금제 [출처](https://2lnr.com/pricing) |
| AutoMotion (`automotion`) | 무료 | 가까운 딜러와 자동차 서비스, 타이어, 유리, 렌터카 지점을 찾고, 예약 가능 시간과 렌터카 가격을 확인하며, 서비스 예약을 하거나 렌터카를 예약합니다. 일부 서비스 예약은... | 상품·서비스 결제 별도 |
| Boat Trips Club (`boat_trips_club`) | 무료 | Boat Trips Club으로 보트 투어, 카타마란, 요트 차터를 탐색합니다. | 상품·서비스 결제 별도 [출처](https://boattripsclub.com/) |
| Calendly (`calendly`) | 무료 | Calendly 예약 링크, 이벤트 유형, 가능한 시간, 예약된 회의와 초대자를 읽고, 일회용 예약 링크를 만들며 승인 후 회의를 취소합니다. | 무료 요금제에서도 API·MCP 이용 가능, 호출 한도 내 무료 [출처](https://digitaloperationsinstitute.com/tools/calendly) |
| Car Rental Brain (`car_rental_brain`) | 무료 | 공항 렌터카 비용, 공급업체 약관, 데스크 운영 시간을 비교합니다. | 상품·서비스 결제 별도 [출처](https://carrentalbrain.com/) |
| ChargingNear.me (`chargingnear_me`) | 무료 | ChargingNear.me는 로그인이나 API 키 없이 미국 공공 전기차 충전 데이터를 제공합니다. 미국 도시, 주소, 랜드마크 근처의 충전소를 찾거나, 경로를 따라 급속 충전 정차지를 찾도록 요청하세요... | 로그인·API 키 없이 무료 |
| crosswalk (`crosswalk`) | 무료 | crosswalk는 메모, 받은편지함, 작업, 파일, crosswalk가 AI 도구 전반에서 동기화되는 공유 메시징 레이어에 Muse를 연결합니다. 새 소식을 묻고, 저장한 모든 내용을 검색하고, 캘린더를 확인하세요... | 전부 무료, 유료 요금제 없음 [출처](https://crosswalk.to/agents/context-link-vs-crosswalk) |
| Despegar (`despegar`) | 무료 | 항공 여정, 유연한 날짜, 월별 가격 추세, 목적지 특가를 검색하고 비교합니다. | 상품·서비스 결제 별도 |
| DoorDash (`doordash_mcp`) | 무료 | 식당 메뉴를 둘러보고 식당 음식과 가까운 매장의 식료품, 간식, 생활용품을 배달 또는 픽업으로 주문하며, 식당 예약을 합니다. | 상품·서비스 결제 별도 |
| Duffel (`duffel`) | 무료 | Duffel을 통해 전체 항공 여정과 호텔 숙박을 검색·예약·취소하고, 픽업 시 결제하는 렌터카를 예약·취소하며, 예약한 여행의 요금을 다시 확인합니다. | 상품·서비스 결제 별도 |
| easyJet (`easyjet`) | 무료 | easyJet 항공편과 휴가 패키지를 검색하고, easyJet 항공편 상태를 확인하며, easyJet 예약 링크를 공유합니다. | 상품·서비스 결제 별도 |
| Eventory (`eventory`) | 무료 | Eventory는 1차 판매와 재판매 채널 전반의 실시간 티켓 시장 데이터에 대한 읽기 전용 접근을 제공합니다. 아티스트, 장소, 이름으로 이벤트를 검색한 뒤 Ticketmaster 1차 시장 재고와 가격 이력을 자세히 살펴보세요... | API 요금제 없이도 매일 무료 크레딧 20개가 갱신되는 MCP 할당량 [출처](https://eventory.ai/mcp) |
| Expedia (`expedia`) | 무료 | Expedia 호텔 등 숙소를 검색하고, 객실 요금을 확인하며, 즉시 결제 요금을 예약하고 불확실한 예약을 복구합니다. | 상품·서비스 결제 별도 |
| Fever (`fever`) | 무료 | Fever에서 이벤트, 체험, 장소를 찾고, 미국 영화·영화관 상영 시간을 확인하며, Fever 예약 링크를 공유합니다. | 상품·서비스 결제 별도 |
| Find a Pro (`find_a_pro`) | 무료 | 미국 도시나 ZIP 코드 근처의 면허를 가진 홈서비스 전문가를 찾고, 각 전문가에 대해 확인된 내용을 보며, 계약업체 면허 번호를 주 기록과 대조합니다. 전문가를 계정에 저장할 수 있습니다. Premium으로는... | 무료 요금제, Premium 별도 [출처](https://findaprohub.com/) |
| FlightAware (`flightaware`) | 무료 | FlightAware에서 날짜별 항공 일정, 실시간 상태, 위치, 항적, 공항 활동을 읽습니다. 지연되거나 취소된 항공편에 보상이나 환불이 필요한지 확인합니다. | 사용자 계정·API 키 없이 관리형 제공, AeroAPI 개인 등급은 월 $5까지 무료 사용량 [출처](https://www.flightaware.com/commercial/aeroapi/) |
| Google Travel (`google-travel`) | 무료 | 숙박의 Google Hotels 주소를 만들며, 브라우저 작업이 해당 지역의 호텔이나 한 호텔에서 각 사이트가 청구하는 금액을 읽습니다. | 상품·서비스 결제 별도 |
| Google Calendar (`google_calendar`) | 무료 | Google 캘린더와 비어 있는·바쁜 시간을 읽고, Google Meet 링크와 적절한 게스트 알림과 함께 이벤트와 회의를 예약·변경·취소합니다. | 무료 계정으로 이용 |
| Grab (`grab_mcp`) | 무료 | GrabMall에서 상품을 발견하고, GrabMart에서 식료품을 주문하며, Grab Dine-out에서 식당 테이블을 찾아 예약합니다. | 상품·서비스 결제 별도 |
| Introwise (`introwise`) | 무료 | Introwise 전문가 계정을 연결해 대화로 코칭·컨설팅 사업을 보고 관리합니다. 다가오는 세션을 확인하고, 약속을 변경하고, 시간을 차단하고, 고객을 조회하고, 최근 항목을 검토할 수 있습니다... | 무료 요금제 [출처](https://introwise.com/pricing) |
| JustPark (`justpark`) | 무료 | JustPark에서 장소 근처의 영국 주차 공간을 검색하고, 공간 세부 정보를 읽고, 사용자의 주차 예약과 차량을 확인하며, 계정에 차량을 추가합니다. | 상품·서비스 결제 별도 |
| Klook (`klook`) | 무료 | Klook에서 명소·테마파크 티켓, 당일 투어와 체험, 철도 패스와 교통, 여행 eSIM과 Wi-Fi, 식사·웰니스 바우처, 호텔을 검색합니다. 패키지 세부 정보, 가격, 예약 가능 여부를 확인하세요... | 상품·서비스 결제 별도 |
| Klynx (`klynx`) | 무료 | Klynx로 비즈니스 사진을 게시물 팩으로 바꿉니다. Instagram, Facebook, TikTok, LinkedIn용 향상된 이미지와 캡션입니다. 짧은 텍스트로 캡션을 작성하고 사진이 충분한지 확인할 수도 있습니다... | 무료 요금제의 월간 허용량 안에서 MCP 호출 이용 [출처](https://app.klynx.ai/pricing) |
| Life360 (`life360`) | 무료 | Life360 서클을 확인합니다. 각 회원이 마지막으로 공유한 위치와 그 시간(가능한 경우), Home, School, Work 또는 다른 저장 장소인지, 얼마나 떨어져 있는지, 누구의 휴대폰 배터리가 부족하거나 위치가 꺼져 있는지 봅니다... | 무료 요금제 |
| Luau (`luau`) | 무료 | 친구들의 가능한 시간을 찾고, 모임을 계획하고, 초대장을 보내며, 게스트 응답, 반복 이벤트, 신청 목록을 관리합니다. | 핵심 기능 무료 이용 [출처](https://luau.co/faq) |
| Lugg (`lugg`) | 무료 | 이사를 예약하거나, 가구를 배달받거나, Facebook Marketplace에서 찾은 물건을 집으로 가져옵니다. | 상품·서비스 결제 별도 |
| Meta Business Manager (`meta_ads`) | 무료 | 표준 VM에서 동의한 비즈니스 포트폴리오, Facebook Page, 전문 Instagram 계정을 나열하고, 광고주의 Meta 광고 계정을 사용해 Facebook·Instagram 광고를 돕습니다. 광고 아이디어와 크리에이티브를 구상하고... | 광고비 별도 |
| Myrealtrip (`myrealtrip_inc`) | 무료 | Myrealtrip으로 항공편, 숙소, 투어, 액티비티를 검색합니다. | 상품·서비스 결제 별도 |
| NYC RSVPs (`nyc_rsvps`) | 무료 | NYC RSVPs로 NYC 식당 예약 시간을 탐색합니다. | 무료 서비스, 계정 불필요 [출처](https://www.nycrsvps.com/mcp) |
| Outlook Calendar (`outlook_calendar`) | 무료 | Outlook과 Microsoft 365 캘린더를 읽고, 이벤트와 회의 초대를 생성·업데이트·삭제합니다. | 무료 요금제 있음 |
| Ozvermont Southern Vermont Stays (`ozvermont_southern_vermont_stays`) | 무료 | Ozvermont Southern Vermont Stays로 숙소를 찾아 예약합니다. | 상품·서비스 결제 별도 |
| Radisson Hotel Group (`radisson_hotel_group`) | 무료 | 목적지, 날짜, 게스트, 예산으로 Radisson 호텔을 검색하며 가격, 예약 가능 여부, 주차·반려동물·접근성·식사 같은 세부 정보를 제공합니다. Radisson 웹사이트에서 호텔을 예약하는 링크도 받을 수 있습니다. | 상품·서비스 결제 별도 |
| Readezvous (`readezvous`) | 무료 | Readezvous는 북클럽을 Muse에 연결해 대화로 책장을 확인하고, 투표를 따르고, 모임을 관리할 수 있게 합니다. 어떤 책이 기다리고 있는지 묻고, 누가 투표했고 무엇이 앞서고 있는지 보고, RSVP와 사람들이 무엇을... | 북클럽 도구 무료 이용 [출처](https://www.readezvous.com/guides/readezvous-with-chatgpt-and-muse) |
| Ryanair (`ryanair`) | 무료 | Ryanair의 가장 저렴한 편도·왕복 요금, 정확한 요금의 항공편, 요금 캘린더, 노선, 공항을 검색해 항공편 카드로 보여주고 ryanair.com에서 예약합니다. | 상품·서비스 결제 별도 |
| SalonRenter for Muse (`salonrenter`) | 무료 | SalonRenter for Muse는 미용·이발 전문가가 미국 전역의 살롱 스위트, 의자, 부스, 전체 살롱을 찾도록 돕습니다. 계정 없이 위치와 예산으로 매물을 검색하고, 실제 투어 가능 여부를 확인하세요... | 상품·서비스 결제 별도 |
| ShopBack (`shopback_mcp`) | 무료 | ShopBack을 통해 가맹점 캐시백과 혜택, 캐시백이 있는 호텔·항공 가격, 캐시백 추적 쇼핑 링크로 돈을 절약합니다. ShopBack Pay 프로모션, eCard, 지정 장소 근처의 아웃렛은 연결된... | 무료 캐시백 계정 |
| Sorted Travel - Find Better Trips (`sorted_travel`) | 무료 | Sorted Travel은 다음에 어디로 갈지 발견하도록 돕습니다. 거주 도시에서 어디로 여행할지 묻고, 예산 내 해변·하이킹 목적지를 찾고, 장소 방문 최적 시기를 확인하고, 현재 날씨와 기후를 확인하세요... | 계정 없이 무료 이용 |
| StayThere (`staythere`) | 무료 | StayThere로 목적지, 날짜, 게스트 수, 반려동물 동반·수영장·수변 같은 필터로 직접 예약 휴가 렌탈을 검색할 수 있습니다. 사진, 편의시설, 설명, 리뷰를 둘러볼 수 있습니다... | 상품·서비스 결제 별도 |
| StayVisible (`stayvisible`) | 무료 | 코스타리카 사마라의 휴가 렌탈 예약 가능 여부, 가격, 숙소 세부 정보를 탐색합니다. | 상품·서비스 결제 별도 [출처](https://www.stayvisible.io/) |
| Stripe (`stripe`) | 무료 | 가맹점의 Stripe 고객, 상품, 쿠폰, 결제, 송장, 구독, 환불, 분쟁을 관리하고 잔액과 지급금을 읽습니다. | 계정 무료, 거래 수수료 별도 |
| Tabico (`tabico`) | 무료 | Tabico는 대화에서 직접 여행 일정을 만들고 관리할 수 있는 여행 계획 커넥터입니다. 날짜와 목적지가 있는 계획을 만들고, 명소, 식당, 호텔, 교통 구간을 날짜별로 추가할 수 있습니다... | 무료 이용 [출처](https://tabico.me/) |
| TheTravelClub.ai (`thetravelclub_ai`) | 무료 | 호텔과 빌라를 발견하고 회원가와 공개 요금을 비교합니다. | 상품·서비스 결제 별도 [출처](https://thetravelclub.ai/about) |
| Ticketmaster (`ticketmaster`) | 무료 | Ticketmaster 이벤트를 찾고, 가능한 티켓, 좌석, 가격을 비교하며, 일치하는 결제 링크를 받습니다. | 상품·서비스 결제 별도 |
| TIX – theatre and live event ticket deals (`tix_au`) | 무료 | TIX로 연극·라이브 이벤트 티켓 특가를 발견합니다. | 상품·서비스 결제 별도 |
| Total Parks (`total_parks`) | 무료 | 호주 홀리데이 파크를 실시간 예약 가능 여부, 가격, 숙박 정보와 함께 찾습니다. | 상품·서비스 결제 별도 |
| Trip.com (`tripcom`) | 무료 | Trip.com 호텔을 찾고 요금을 비교해 승인한 재확인 상품을 예약합니다. | 상품·서비스 결제 별도 |
| Trvlrr (`trvlrr`) | 무료 | Trvlrr로 여행을 계획하고 정리합니다. | 무료 요금제, MCP 연결·조회 무료 [출처](https://trvlrr.app/pricing) |
| Turkish Airlines (`turkish_airlines`) | 무료 | Turkish Airlines 항공편을 검색하고 운항 상태와 예약 내역을 확인합니다. | 상품·서비스 결제 별도 |
| Wander (`wander`) | 무료 | Wander 숙소를 찾고 예약 가능 여부와 가격을 비교합니다. | 상품·서비스 결제 별도 |
| Warp (`warp`) | 무료 | 화물 및 소포 요금을 비교하고 국내외 배송을 예약하며 배송을 추적하고 운송 서류와 송장을 확인합니다. | 상품·서비스 결제 별도 [출처](https://www.wearewarp.com/self-serve-portal) |
| WebCAD (`webcad`) | 무료 | WebCAD는 기계 부품과 조립체를 쉬운 말로 설명하면 실제 3D 모델로 만들어 줍니다. 플레이트, 브래킷, 기어, 링키지 등을 설계하고 제작해 충돌, 조인트 등을 검사할 수... | 무료 요금제 매월 AI·시뮬레이션 크레딧, MCP 빌드 무과금 [출처](https://www.webcad.ca/pricing) |
| Wigoo (`wigoo`) | 무료 | Wigoo는 로그인이나 계정 생성 없이 전 세계 국가와 지역의 여행용 eSIM 요금제를 둘러보고 비교할 수 있게 합니다. 이용 가능한 목적지를 묻고 고정 데이터 요금제와 무제한 일일 패스를 비교하며 확... | 상품·서비스 결제 별도 |
| Wix (`wix`) | 무료 | 사용자의 Wix 웹사이트를 관리하고 게시하며, 사이트 API로 스토어 상품, 주문, 예약, 연락처를 다루고 Wix 개발자 문서를 검색합니다. | 무료 요금제, API 호출료 없음 [출처](https://www.wix.com/blog/how-much-does-wix-headless-cost) |
| Babia (`babia`) | 유료 | Babia는 젖병 수유, 기저귀 교체, 낮잠, 약, 체중, 메모를 기록하고 확인하는 아기 기록 앱입니다. Babia 계정을 연결해 일어난 일을 말하기만 하면 기록하고, 아기에 대해 물어보세요... | 14일 체험 후 일회성 결제 [출처](https://www.instagram.com/reel/DfJrVhwMSLP/) |
| Circle (`circle`) | 유료 | Circle로 Muse에서 온라인 커뮤니티를 운영할 수 있습니다. 회원, 스페이스, 강좌, 이벤트를 보고, 독려가 필요한 회원을 찾고, 접근 그룹과 페이월을 관리하며, 게시물을 발행·고정하고, 라이브 세션을 예약합니다. | 무료 요금제 없이 체험 후 구독 [출처](https://marketingshot.com/blog/circle-pricing) |
| Engentfy Cadence (`engentfy_cadence`) | 유료 | Engentfy Cadence는 면허를 가진 미국 주거용 부동산 중개인이 모든 거래와 리드를 놓치지 않도록 돕습니다. 무료 Engentfy 계정을 연결하면 Muse가 새 리드의 후속 계획을 작성하고, 진행 중인 거래의 판매자 업데이트를 작성할 수 있습니다... | 플러그인 월 $4.99 구독 필요, 무료 계정만으로는 이용 불가 [출처](https://engentfy.com/plugins/cadence) |
| findtime.io (`findtime_io`) | 유료 | 시간대를 비교하고, 회의 시간을 찾고, 예약 요청과 약속을 관리하며, 일광 절약 시간 변경 전반의 반복 일정을 확인합니다. | 무료는 회의 3회까지, 이후 결제 필요 [출처](https://findtime.io/booking/claim/?gad_campaignid=24084781860) |
| Invitio (`invitio`) | 유료 | Invitio로 RSVP 추적, 게스트 목록, 좌석 테이블, 체크인 요약을 갖춘 디지털 이벤트 초대장을 만들고 관리할 수 있습니다. 이 커넥터로 카탈로그 템플릿에서 초대장을 만들거나 업데이트하거나... | 무료는 5명 체험 수준, 실사용 유료 [출처](https://invitio.events/en-US/planes) |
| Kaizer (`kaizer`) | 유료 | Kaizer는 Muse를 Kaizer 개인 트레이너 계정에 연결해 AI 기반 훈련 루틴을 생성·편집하고, 고객 진행 상황과 운동 이력을 추적하며, 캘린더와 세션 예약을 관리하고, 모니터링할 수 있게 합니다... | 14일 체험 후 유료 구독, 무료 요금제 없음 [출처](https://kaizer.app/en/pricing) |
| Kukini (`kukini`) | 유료 | 가정 식사 계획, 레시피, 쇼핑 목록, 캘린더 이벤트를 관리합니다. | AI 어시스턴트 접근은 Premium 구독 [출처](https://apps.apple.com/us/app/kukini-family-organizer/id1408133031) |
| RoyalBook (`royalbook`) | 유료 | RoyalBook은 이발사 캘린더를 Muse에 연결해 일정을 확인하고, 빈 시간대를 찾고, 약속을 예약·변경하고, 시간을 차단하고, 고객 요청을 확인·취소하며, 현금 팁과 결제 방법을 기록할 수 있게 합니다... | Barber Pro 유료 계정 필요 |
| Timeline: Trips & Places (`timeline_trips_places`) | 유료 | Timeline: Trips & Places는 Muse를 Timeline iPhone 앱의 개인 위치 기록에 연결합니다. 특정 날짜에 무엇을 했는지 묻고, 지난주 요약을 받고, 장소를 마지막으로 방문한 때를 조회하거나... | Timeline Pro 구독 필요 |
| Vritto (`vritto`) | 유료 | 활성화된 Vritto 모듈에서 작업, 메모, 쇼핑 목록, 연락처, 여행 등 기록을 찾고 만들고 수정합니다. 변경 제안을 검토하고 개요를 확인하며 공개 참조 데이터를 조회합니다. | 유료 구독 필요(체험만 무료) [출처](https://vritto.app/) |
| Zendesk (`zendesk`) | 유료 | Zendesk 지원 티켓: 고객 티켓을 찾아 요약하고, 티켓을 만들고, 답글을 추가하며, 상태, 우선순위, 담당자, 그룹을 업데이트합니다. 사용자, 조직, 채팅, SLA 정책, 만족도 평... | 구독 필요 |

## 쇼핑·결제·배달 (73개)

무료 58개, 유료 13개, 미확인 2개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| Argos (`argos`) | 무료 | Argos UK 카탈로그를 검색하고 상품 정보와 가격을 비교하며 가까운 매장 재고나 우편번호 배송 가능 여부를 확인한 뒤 argos.co.uk에서 구매합니다. | 상품·서비스 결제 별도 |
| Arthr (`arthr`) | 무료 | Arthr는 계정 없이 실시간 대출기관 데이터로 호주 주택대출 질문에 답합니다. 대출 가능 금액, 특정 구매가 여러 대출기관에서 상환 가능한지, 인지세를 얼마나 낼지 등을 물... | 계정 없이 MCP 무료 [출처](https://www.arthr.com.au/mcp) |
| Aura Historia (`aura_historia`) | 무료 | Aura Historia는 Muse에서 딜러와 경매사의 골동품, 예술품, 수집품을 검색할 수 있게 합니다. 스타일, 시대, 가격으로 작품을 찾고 등록 상품의 가격 이력과 유사 상품을 보며 경매를 둘러보고... | 무료 요금제 검색 무제한 [출처](https://aura-historia.com/en) |
| Boulanger (`boulanger`) | 무료 | 세탁기와 TV부터 노트북과 푸드프로세서까지, 리퍼브 상품을 포함해 Boulanger의 프랑스 전자제품 및 가전 카탈로그를 둘러보고 검색합니다. 상품 추천을 받고 가격 등으로 모델을 비교... | 상품·서비스 결제 별도 |
| Box (`box`) | 무료 | Box 파일과 폴더를 찾고 읽고 업로드, 다운로드, 이동, 공유, 복원하며 댓글과 메타데이터를 관리합니다. | 무료 요금제, MCP 전 요금제 제공·AI 도구는 유료 플랜 [출처](https://docs.box.com/en/box-mcp/pricing) |
| Capital One Shopping (`capital_one_shopping`) | 무료 | Capital One Shopping의 리워드율, 쿠폰, 추천 혜택을 찾습니다. | 상품·서비스 결제 별도 |
| Careem (`careem`) | 무료 | Careem으로 음식, 식료품, 소포 배달을 주문합니다. | 상품·서비스 결제 별도 |
| Carrefour (`carrefour`) | 무료 | 프랑스 Carrefour에서 식료품을 사서 집으로 배달받거나 Drive 픽업합니다. 매장을 찾고 상품을 검색하며 연결된 Carrefour 계정의 장바구니를 구성해 Muse 브라우저에서 carrefour.fr로 결제합니다. | 상품·서비스 결제 별도 |
| CheapestInIndia (`cheapestinindia`) | 무료 | 인도 소매업체 간 상품 가격을 비교하고 가격 추이를 살펴봅니다. | 계정 없이 MCP 무료 가격 비교 [출처](https://mcp.cheapestinindia.com/) |
| CULT BEAUTY (`cult_beauty`) | 무료 | CULT BEAUTY 스킨케어, 메이크업, 향수, 헤어케어를 검색하고 주문, 배송, 리워드 포인트를 확인하며 장바구니와 위시리스트를 관리합니다. 결제는 CULT BEAUTY 웹사이트에서 합니다. | 상품·서비스 결제 별도 |
| Deal.ai (`deal_ai`) | 무료 | Deal.ai는 Amazon, Walmart, Target, Best Buy 등 주요 스토어의 실시간 미국 상품 가격과 딜을 어시스턴트에 연결합니다. 구매 추천을 묻고, 눈여겨본 가격이... | 무료 계정 MCP, 시간당 요청 한도 내 무료 [출처](https://glama.ai/mcp/connectors/ai.deal/deal-ai) |
| Debenhams (`debenhams`) | 무료 | Debenhams에서 의류, 뷰티, 홈 상품 등을 검색하고 사이즈, 재고, 가격, 영국 배송을 확인하며 프로모션 코드를 적용해 장바구니를 구성하고 debenhams.com에서 결제합니다. | 상품·서비스 결제 별도 |
| Dinner Button (`dinner_button`) | 무료 | Dinner Button은 레시피 상자, 식료품 보관함, 식단 계획, 쇼핑 목록을 연결해 한 주 저녁 식사를 계획하고, 이미 가진 재료로 만들 수 있는 요리를 찾고, 링크에서 레시피를 저장하고, 보관함을 관리하며... | 베타 기간 무료, 일일 AI 허용량 [출처](https://dinnerbutton.com/faq) |
| DMI Tools (`dmi_tools`) | 무료 | DMI Tools는 dmitools.com 다이아몬드 코어 드릴 비트 카탈로그를 검색하고 직경, 나사산, 재질로 알맞은 비트를 찾으며 재고와 USD 소매 가격을 확인하고 바로 결제할 수 있는 장바구니 링크를 만들 수 있게 합니다. L... | 상품·서비스 결제 별도 |
| Enshape (`enshape`) | 무료 | Enshape로 식사 일지와 영양을 추적합니다. | 무료 요금제, MCP 하루 45회 무료 [출처](https://enshapeapp.com/integrations) |
| ForthClear (`forthclear`) | 무료 | 잉여, 과잉 재고, 반품 상품을 위한 비즈니스 마켓플레이스 ForthClear를 검색하고 판매자에게 대량 견적을 요청합니다. 구매자 계정으로 로트를 사서 결제하고, 견적을 수락하고, 주문을 추적하거나 취소하고, 열... | 구매자 수수료 없음, 판매 시 5%는 거래 결제 별도 [출처](https://forthclear.io/pricing) |
| GarageScout (`garagescout`) | 무료 | GarageScout로 판매 중인 차량, 기록된 판매, 차량 이력을 조사합니다. | 무료 요금제(Member) [출처](https://www.garagescout.ai/) |
| Gift Genius (`gift_genius`) | 무료 | 관심사, 행사, 예산에 맞는 선물 아이디어를 찾습니다. | 계정 없이 MCP 무료 [출처](https://www.giftgenius.io/assistant-app) |
| Google Tasks (`google_tasks`) | 무료 | 마감일, 하위 작업, 순서, 완료를 포함해 사용자의 Google Tasks 목록과 작업을 찾고 관리합니다. | 무료 서비스, API·MCP Standard Tier 무과금 [출처](https://developers.google.com/workspace/guides/quota-usage-tiers) |
| Gopuff (`gopuff`) | 무료 | Gopuff에서 신선식품, 간식, 음료, 주류를 포함한 식료품과 생활용품을 최소 15분 만에 배달 주문하고 주문을 추적, 취소합니다. | 상품·서비스 결제 별도 |
| Grubhub (`grubhub`) | 무료 | 요리 종류나 음식으로 가까운 식당을 찾고 최신 메뉴를 둘러보며 배달이나 픽업으로 음식을 주문합니다. | 상품·서비스 결제 별도 |
| Help Me Find Jobs (`help_me_find_jobs`) | 무료 | HelpMeFindJobs 계정을 연결해 키워드, 위치, 급여, 근무 형태, 고용 형태로 미국 구인 공고를 검색하고, 전체 공고 내용을 보고, 북마크를 저장하거나 제거하고, 저장한 공고 목록을 확인하고, 프... | 구직자 무료 [출처](https://codex-plugin-stats.com/plugins/help-me-find-jobs) |
| Ibotta (`ibotta`) | 무료 | Ibotta 계정을 연결해 상품이나 브랜드로 캐시백 혜택을 검색하고, 특정 소매업체의 혜택을 둘러보고, 혜택을 보고 계정에 담고, 현재 잔액과 적립 내역을 확인하고, 보너스... | 무료 캐시백 계정 |
| IFTTT (`ifttt`) | 무료 | IFTTT를 Muse에 연결해 대화로 Applet을 만들고 관리하고 자동화합니다. 게시된 Applet을 둘러보고 활성화하며, 좋아하는 서비스 간 트리거와 동작을 연결해 새로 만들... | 무료 요금제 매월 1,000크레딧, MCP 포함 [출처](https://ifttt.ai/plans) |
| Ilu Rennik (`ilu_rennik`) | 무료 | Ilu Rennik은 보험 증권 번호, 갱신일, 의사, 계정, 문서 등 삶을 운영하는 사실을 선반에 정리해 보관하고 어떤 대화에서든 꺼낼 수 있게 하는 개인 금고입니다... | 무료 요금제, 연결 AI 1개 포함 [출처](https://www.ilurennik.com/knowledge) |
| Instacart (`instacart`) | 무료 | 사용자가 선택한 매장에서 식료품을 찾고 배달이나 픽업용 Instacart 장바구니를 구성, 업데이트하며 결제 링크를 제공합니다. | 상품·서비스 결제 별도 |
| instore (`instore`) | 무료 | 미국 전역 오프라인 소매점의 실시간 매장 재고를 확인합니다. 뉴욕, 로스앤젤레스, 샌프란시스코 커버리지가 가장 강합니다. 의류, 신발, 가방, 액세서리, 주얼리, 뷰티, 향... | 계정 없이 무료 조회 |
| KakaoPay (`kakaopay`) | 무료 | 구매를 승인한 뒤 지원되는 결제처에서 KakaoPay 계정으로 결제합니다. | 상품·서비스 결제 별도 |
| Kavak (`kavak`) | 무료 | Kavak 차량 재고를 검색하고 차량을 살펴보며 정책 질문에 답하고 허브와 서비스를 찾습니다. | 상품·서비스 결제 별도 |
| LOOKFANTASTIC (`lookfantastic`) | 무료 | LOOKFANTASTIC 뷰티, 스킨케어, 헤어케어를 검색하고 주문, 배송, 리워드 포인트를 확인하며 장바구니와 위시리스트를 관리합니다. 결제는 LOOKFANTASTIC 웹사이트에서 합니다. | 상품·서비스 결제 별도 |
| Lulu Hypermarket (`lulu_hypermarket`) | 무료 | UAE, 사우디아라비아, 카타르, 쿠웨이트, 오만의 Lulu Hypermarket에서 식료품을 삽니다. 상품을 검색하고 가격과 Happiness 포인트를 확인하며 Lulu 장바구니를 구성해 Muse 브라우저에서 Lulu 웹사이트로 결제합니다. | 상품·서비스 결제 별도 |
| Mempipe (`mempipe`) | 무료 | Mempipe는 Mempipe Spaces를 어시스턴트에 연결해 대화에서 저장된 문서를 검색하고 읽고 작업할 수 있게 합니다. 파일 전반에 질문해 출처 구절이 인용된 답을 받고... | 무료 요금제, MCP는 에이전트 크레딧 무소모 [출처](https://www.mempipe.ai/pricing/) |
| Mercury (`mercury`) | 무료 | Mercury 재무 데이터를 읽고 예산, 영수증, Books 회계를 관리하며 결제와 이체를 요청합니다. | 무료 계정·기본 API 이용 가능, 일부 API는 유료 플랜 |
| MYPROTEIN (`myprotein`) | 무료 | MYPROTEIN 스포츠 영양, 보충제, 액티브웨어를 검색하고 주문, 배송, 리워드 포인트를 확인하며 장바구니와 위시리스트를 관리합니다. 결제는 MYPROTEIN 웹사이트에서 합니다. | 상품·서비스 결제 별도 |
| Pantry Persona (`pantry_persona`) | 무료 | Pantry Persona는 Muse에서 주방을 관리합니다. 영수증으로 식료품 보관함을 업데이트하고 가진 재료로 만들 수 있는 레시피를 찾고 가족의 선호와 알레르기에 맞춰 식사를 계획하며 쇼핑 목록을 만... | 무료 요금제 핵심 무료 [출처](https://www.pantrypersona.com/pricing) |
| Pantryfy (`pantryfy`) | 무료 | 식료품 보관함 물품, 유통기한, 레시피, 주간 식단 계획, 쇼핑 목록을 관리합니다. | 무료 요금제, OAuth MCP 무료·개인 API 키는 유료 [출처](https://www.pantryfy.ai/blog/best-pantry-inventory-apps) |
| PayPal (`paypal`) | 무료 | 구매를 승인한 뒤 지원되는 결제처에서 PayPal 계정으로 결제합니다. | 상품·서비스 결제 별도 |
| PCExpress (`pcexpress`) | 무료 | PCExpress 매장에서 캐나다 식료품을 삽니다. 가까운 매장과 상품을 찾고 연결된 PCID 계정의 장바구니를 관리하며 소매업체 결제 링크를 제공합니다. | 상품·서비스 결제 별도 |
| Piki (`piki`) | 무료 | 멕시코 마켓플레이스 Piki에서 중고 물품을 검색하고 구매합니다. 가격은 페소이며 멕시코 내 배송됩니다. 계정 없이 등록 상품과 카테고리를 둘러볼 수 있습니다. 무료 Piki 계정으로 Muse가 보여줄 수... | 상품·서비스 결제 별도 |
| PointBagel: Credit Card Rewards (`pointbagel`) | 무료 | PointBagel: Credit Card Rewards는 Muse를 PointBagel 지갑에 연결해 어느 매장이나 카테고리에서 어떤 카드를 쓸지 묻고, 전체 포인트 포트폴리오와 추정 가치를 보고, 카드 연회비가... | 무료 요금제 [출처](https://pointbagel.com/pricing) |
| Printify (`printify`) | 무료 | Printify의 주문 제작 카탈로그를 살펴보고 사용자 상점의 제품, 아트워크 업로드, 게시 및 이행 주문을 관리합니다. | 무료 요금제, 상품·서비스 결제 별도 |
| Rankify (`rankify`) | 무료 | 무료 Rankify 계정으로 웹사이트의 Google 및 AI 검색 성과를 확인합니다. SEO 점수, 키워드 순위, 실행 계획, 월간 SEO 브리프, 키워드 아이디어, 작성된 콘텐츠와 Autopilot 활동... | 무료 요금제 월 5크레딧 반복 제공 [출처](https://www.gorankify.com/pricing) |
| Rappi (`rappi_mcp`) | 무료 | 저장된 Rappi 주소와 선택한 음식을 사용해 멕시코 또는 브라질에서 음식점을 찾고 장바구니를 준비합니다. Muse가 장바구니를 준비하고 확인한 뒤, 검토하고 결제와 구매를 마칠 수 있는 링크를 전달합니다... | 상품·서비스 결제 별도 |
| Relay (`relay`) | 무료 | Relay Shopping으로 실시간 커머스 소스에서 제품을 검색하고 가격, 상태, 브랜드, 카테고리로 필터링하며 현재 판매자 제안의 가격과 재고를 확인합니다. 최대 다섯 개 제품... | 상품·서비스 결제 별도 |
| Shop Pay (`shop-pay`) | 무료 | 구매를 승인한 뒤 Shop Pay 지갑에 저장된 카드로 결제합니다. | 상품·서비스 결제 별도 |
| Shopee (`shopee`) | 무료 | Shopee에서 쇼핑합니다: 제품을 검색하고 리스팅을 확인하며 주문 가격을 추정합니다. | 상품·서비스 결제 별도 |
| Spill: Singapore Deals (`spill_singapore_deals`) | 무료 | Spill로 싱가포르의 프로모션과 특가 혜택을 찾습니다. | 무료, 계정 불필요 [출처](https://spill.sg/about) |
| Spreeflo (`spreeflo`) | 무료 | Spreeflo 계정의 마케팅 및 CRM 데이터를 분석하고 관리합니다. 캠페인, 양식, 웹사이트 결과를 조회해 차트로 표시하고 연락처, 회사, 거래, 작업, 메모를 다룹니다. 만들 수 있습니다... | 무료 요금제에 MCP 포함 [출처](https://spreeflo.com/pricing) |
| Starbucks (`starbucks`) | 무료 | Starbucks 메뉴를 추천하고 가격을 확인해 픽업 주문을 넣으며 저장된 Starbucks Card를 충전합니다. | 상품·서비스 결제 별도 |
| Link (`stripe-link`) | 무료 | 기본 구매 승인을 거친 뒤, 사용자의 Link 지갑에 저장된 카드에서 자금을 조달한 일회용 카드로 판매자에게 결제합니다. | 상품·서비스 결제 별도 |
| Sweetgreen (`sweetgreen`) | 무료 | 미국 Sweetgreen 매장과 메뉴를 찾고 장바구니를 구성해 결제 링크를 받습니다. | 상품·서비스 결제 별도 |
| TestBunny (`testbunny`) | 무료 | TestBunny로 스토어나 사이트에서 A/B 테스트와 전환율 검토를 실행합니다. 페이지를 검토하고 스토어를 스캔하며 쇼핑객 감사를 실행하고 테스트 결과, 히트맵, 세션 녹화를 조회합니다. 또한 작성하고 실행할 수 있습니다... | 무료 요금제 포함 전 플랜 MCP 이용 가능 [출처](https://www.testbunny.ai/) |
| The Meal Plan Vault (`the_meal_plan_vault`) | 무료 | The Meal Plan Vault는 레시피 보관함, 주간 식단, 식료품 저장고, 장보기 목록을 연결해 이미 가진 재료로 저녁 식사를 계획하고 고기 없는 날 같은 식단 선호를 유지하며 대량 조리하고 남은 음식을 추적할 수 있게 합니다... | 무료 요금제 MCP 포함, 에이전트 변경 월 30회 [출처](https://www.mealplanvault.com/pricing) |
| UCP (`ucp`) | 무료 | Meta Catalog에서 적격 UCP 제품을 찾고 가격을 확인해 직접 결제와 선택적 장바구니로 구매하며 연결된 지갑으로 결제하고 주문을 추적하며 열린 결제를 취소합니다. | 상품·서비스 결제 별도 |
| Walmart (`walmart`) | 무료 | Walmart 미국 카탈로그를 검색하고 Walmart 쇼핑 어시스턴트에게 묻고 Walmart 장바구니를 구성해 승인한 주문을 넣습니다. | 상품·서비스 결제 별도 |
| WEM Price Compare (`wem_price_compare`) | 무료 | WEM Price Compare로 제품을 검색하고 소매점 가격을 비교합니다. | 상품·서비스 결제 별도 |
| WoopSocial (`woopsocial`) | 무료 | WoopSocial로 Instagram, Facebook, LinkedIn, TikTok, Pinterest, YouTube, X, Threads, Bluesky를 포함한 연결된 소셜 계정에 게시물을 만들고 예약해 게시합니다. 즉시 게시하거나 예약할 수 있습니다... | 무료 요금제 API·MCP 포함, 월 30크레딧 반복 [출처](https://woopsocial.com/pricing) |
| Xevol (`xevol`) | 무료 | Xevol을 연결해 Xevol 워크스페이스의 회사, 연락처, 거래를 조회합니다. 업계, 담당자, 조사 상태별로 회사를 나열하고 필터링하며 배경과 관련 거래가 있는 연락처를 살펴봅니다... | 레코드 조회·편집은 크레딧 무소모, 에이전트 작업만 일회성 100크레딧 [출처](https://xevol.com/xevol/crm-app) |
| Arketa (`arketa`) | 유료 | Arketa 스튜디오 계정을 연결해 비즈니스에 대해 쉬운 말로 질문하고 즉시 답을 받습니다. 주의가 필요한 주간 브리핑을 받고, 기간별 매출 추이와 KPI를 추적하며, 클... | 구독 필요, 체험 후 유료 [출처](https://www.arketa.com/pricing) |
| ASO Studio (`aso_studio`) | 유료 | ASO Studio는 App Store와 Google Play 성장 도구를 Muse로 가져옵니다. 스토어를 검색하고 수요와 난이도로 키워드를 평가하며 인기 차트를 확인하고 경쟁사를 분석하며 스토어 등록 정보와 Apple Ads 또는 Go... | 무료 체험 후 유료 구독 필요 [출처](https://asostudio.app/vs/applyra) |
| Deglaze (`deglaze`) | 유료 | 사용자의 Deglaze 레시피, 식단 계획, 요리 기록, 식료품 목록을 읽고 업데이트합니다. | AI 어시스턴트 연동은 Pro 구독 필요 [출처](https://hearsmart.org/review/deglaze) |
| HighLevel (`ghl`) | 유료 | HighLevel CRM 연락처, 기회와 파이프라인, 예약, 워크플로 자동화와 캠페인, 송장과 결제를 관리하고 고객 대화 메시지를 읽고 보내거나 예약합니다. | 유료 구독 필요 |
| Guidejar (`guidejar`) | 유료 | Guidejar는 Guidejar 작업공간에 저장된 단계별 가이드와 글을 만들고 검색하고 업데이트할 수 있게 합니다. 구조화된 단계로 새 가이드를 작성하고 기존 가이드에 개별 단계를 삽입하거나 제거할 수 있으며,... | 유료 요금제(Plus 이상) 필요 |
| Manifest (`manifest`) | 유료 | Manifest는 소유한 모든 것의 기록을 만들고 관리할 수 있게 하는 가정 재고 커넥터입니다. 방별로 물품을 추가하고 구매일, 가격, 일련번호를 조회하며 만료 예정인 보증을 확인... | 7일 무료 체험 후 유료 요금제 |
| Peristyle Grocery Cart (`peristyle_grocery_cart`) | 유료 | Peristyle Grocery Cart는 레시피와 식단 계획을 Muse에서 식료품 장바구니로 바꿉니다. 레시피를 찾고 재료를 Kroger나 Walmart 상품에 맞추며 식료품 보관함과 선호를 관리하고 장바구니를 구성합니다. | 장바구니 3회 무료 후 유료 구독 [출처](https://peristyle.io/) |
| QuickBooks (`quickbooks`) | 유료 | 손익, 미수금, 미지급금, 업계 벤치마크 등 QuickBooks 회계 보고서와 직원, 급여명세서, 준비 상태, 세금 설정 등 급여 정보를 조회합니다. 고객, 제품... | 유료 구독 필요 |
| Shelvio (`shelvio`) | 유료 | Shelvio에서 재판매 품목을 관리합니다. Muse가 품목을 찾고 사진으로 리스팅을 만들며 리스팅 문구와 가격을 수정하고 다른 마켓플레이스에 붙여넣을 문구를 제공합니다. 연결된 eBay... | 3일 체험 후 구독 필요 [출처](https://shelvio.ai/pricing/) |
| Shopify (`shopify`) | 유료 | 제품, 컬렉션, 재고, 주문, 고객, 할인, 보고서, 샘플 카탈로그를 포함해 Shopify 스토어를 설정하고 운영합니다. | 유료 구독 필요 |
| ShopsBuilder (`shopsbuilder`) | 유료 | ShopsBuilder로 대화를 통해 온라인 스토어를 설정하고 관리합니다. 스토어, 제품 카테고리, 변형·이미지·가격이 있는 제품을 만들고 판매 채널에 게시하며 재고를 관리합니다... | 기존 스토어 구독 필요 (설명 명시) |
| Tessie (`tessie`) | 유료 | Tessie를 통해 사용자의 Tesla 차량 상태, 위치, 배터리를 조회하고 지원되는 차량 명령을 보냅니다. | 무료 체험 후 구독 또는 일시불 결제 필요 [출처](https://apps.apple.com/us/app/tessie/id1496718223) |
| Wendy (`wendy`) | 유료 | Wendy에서 주식과 지수에 대한 기술적 분석과 옵션 분석을 받습니다. 종목의 딜러 감마 노출, 지지·저항 수준, 예상 가격 범위, 시장 국면, 가격 구조를 확인할 수 있습니다. 또한... | 7일 체험 후 월 $10 |
| Body Trainer (`body_trainer`) | 미확인 | Body Trainer 계정을 연결해 칼로리, 다량영양소, 미량영양소를 추적하고, 설명 입력이나 바코드 스캔으로 음식을 기록하며, 텍스트나 사진으로 AI 영양 추정치를 받고, 보... | AI 크레딧 소모하나 무료 지급·요금제 확인 불가 [출처](https://tedix.dev/apps/body-trainer/) |
| SOS Invoice (`sos_invoice`) | 미확인 | SOS Invoice로 청구서와 견적을 만들고 관리하며 결제와 지출을 기록하고 재고를 추적하며 사업 재정을 검토합니다. 청구서나 견적을 작성해 발행하고 고객에게 이메일로 보내며 확인합니다... | 무료 요금제 사용 가능 범위 확인 불가 [출처](https://www.appbrain.com/app/sos-invoicing-inventory/com.srlatch.invoices) |

## 미디어·콘텐츠 제작 (86개)

무료 54개, 유료 32개, 미확인 0개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| Adobe (`adobe`) | 무료 | Adobe 프로 도구로 디자인하고 결합하고 편집합니다. | 게스트·무료 계정으로 커넥터 사용 가능, 일부 도구만 유료 플랜 [출처](https://helpx.adobe.com/ph_fil/creative-cloud/apps/integration-with-other-apps/adobe-connectors/adobe-for-claude.html) |
| Agentman Skills (`agentman_skills`) | 무료 | Agentman에서 팀의 재사용 가능한 스킬 라이브러리를 다룹니다. Muse가 스킬을 찾아 열어 사용하고 스킬을 만들고 업데이트하며 GitHub, 링크, zip 파일에서 가져오고 버전을 비교합니다. 또한 게시할 수 있습니다... | 무료 요금제 (스킬 10개·3명) [출처](https://www.agentman.ai/agentskills/pricing) |
| Beehiiv (`beehiiv`) | 무료 | Beehiiv 뉴스레터, 게시물, 구독자, 자동화, 커뮤니티를 관리하고 발행 분석을 조회합니다. | 무료 요금제 API·MCP 읽기 가능, 쓰기는 유료 플랜 [출처](https://newsletterpricing.com/guides/beehiiv-api-pricing/) |
| BulkPublish (`bulkpublish`) | 무료 | 소셜 게시물을 작성·예약·게시하고 미디어를 관리하며 댓글과 받은편지함 메시지에 답하고 분석을 조회합니다. | 무료 요금제 API 일 10회, X 게시만 별도 크레딧 [출처](https://www.bulkpublish.com/pricing/) |
| Buzzfy (`buzzfy`) | 무료 | Buzzfy로 소셜 계정 인사이트, 게시, 메시지 관리를 합니다. | MCP 조회 무료, 발행·DM·답글은 유료 플랜 [출처](https://buzzfy.co/mcp) |
| Callbox (`callbox`) | 무료 | Callbox는 Chrome 확장 프로그램으로 Google Meet, Zoom, Microsoft Teams 또는 모든 브라우저 탭의 통화를 녹음하고 오디오와 전사본을 Google Drive에 저장합니다. Callbox를 Muse에 연결해 전사본을 읽고 검색합니다... | 무료 요금제에 MCP 포함, 전사 월 5시간 [출처](https://callbox.cc/) |
| Canva (`canva`) | 무료 | 소셜 게시물, 프레젠테이션, 포스터, 전단 등 Canva 디자인을 만들고 편집하며 이미지를 생성하고 배경을 제거하며 디자인을 크기 조정해 내보내고 브랜드 템플릿과 자산을 사용합니다. | 무료 요금제 MCP 사용 가능, 월 AI 허용량 반복 제공 [출처](https://sketchfocus.com/tools/canva/) |
| Connily (`connily`) | 무료 | 전자상거래 브랜드의 소셜 미디어 게시물을 관리하고 성과를 추적합니다. | 무료 요금제 (월 5개 제작) [출처](https://www.connily.com/pricing) |
| DeluxeFX (`deluxefx`) | 무료 | 편집 가능한 DeluxeFX 프리셋으로 노출, 화이트 밸런스, 영화 같은 스타일링을 적용합니다. | 사진 편집·MCP 무료 범위 있음, 비디오 등 일부는 Pro 구독 [출처](https://apps.apple.com/us/app/deluxefx-video-photo-editor/id520664855) |
| DNS Doctor (`dns_doctor`) | 무료 | DNS Doctor로 모든 도메인의 이메일 설정과 DNS를 확인합니다. SPF, DKIM, DMARC 문제를 스캔하고 레코드와 전역 전파를 확인하며 게시할 DMARC 레코드를 받고 실제 이메일 인증 방식을 테스트합니다... | 스캔·MCP 무료 한도 반복, 초과분과 벌크 호출은 건당 과금 [출처](https://dnsdoctor.dev/pricing) |
| Dream Render (`dreamrender`) | 무료 | 제품 사진이나 아이디어로 완성된 다중 장면 비디오 광고와 소셜 비디오를 만들고 편집 가능한 Dream Render 프로젝트로 보관합니다. | 주간 무료 크레딧 반복 제공, 추가 크레딧은 유료 [출처](https://dreamrender.com/faq) |
| EstimateKit (`estimatekit`) | 무료 | 고객을 관리하고 템플릿과 가격표에서 견적을 작성하며 작업, 청구서, 사업 우선순위를 검토합니다. | 커넥터 포함 소프트웨어 무료, 에이전트 초안 월 약 100개 [출처](https://estimatekit.com/pricing) |
| Facebook (`facebook_cli`) | 무료 | 사용자의 Facebook 친구, 프로필, 타임라인, 게시물, 댓글, 반응, 피드, 스토리, 그룹, 이벤트, 저장된 항목을 읽고 사용자로 게시하고 댓글을 달며 그룹을 포함해 이벤트를 만들고 편집하거나 삭제합니다... | 무료 서비스 |
| Figma (`figma`) | 무료 | 구성 요소, 변수, 라이브러리, 자산과 함께 Figma 디자인과 FigJam 보드를 검사하고 디자인을 코드로 변환하며 디자인을 편집하고 FigJam 다이어그램과 순서도를 생성하며 Code Connect로 구성 요소를 매핑합니다. | Starter 무료 요금제 MCP 월 20회 반복 [출처](https://better-design.com/blog/figma-mcp) |
| Fizzy (`fizzy`) | 무료 | Fizzy를 Muse에 연결해 대화를 통해 보드, 카드, 알림을 읽고 관리합니다. 보드와 열을 살펴보고 담당자, 태그, 활동별로 카드를 검색하고 필터링하며 체크리스트가 있는 카드를 만듭니다... | 전 사용자 무료 [출처](https://www.thetoolpicker.com/blog/tech-news/software-kanban-fizzy-is-now-free-for-all-users) |
| Frank AI Researcher (`frank_ai_researcher`) | 무료 | Frank AI Researcher를 Muse에 연결해 워크플로를 벗어나지 않고 AI 기반 고객 조사 연구를 설정하고 관리합니다. 조사 연구를 만들고 게시하며 주제가 있는 구조화된 인터뷰 가이드를 만들 수 있습니다... | 무료 요금제 MCP 포함, 월 600크레딧 반복 [출처](https://www.hifrank.ai/pricing) |
| Google Contacts (`google_contacts`) | 무료 | Google Contacts를 검색하고 사람들의 이름, 이메일 주소, 전화번호를 만들거나 편집하거나 삭제합니다. | 무료 서비스 |
| Google Docs (`google_docs`) | 무료 | Docs로 보관하는 메모와 공유 노트북을 포함해 사용자의 Google 문서를 읽고 만들고 편집합니다. | 무료 요금제 있음 |
| Google Forms (`google_forms`) | 무료 | Google Forms 설문조사를 만들고 편집해 게시하며 올바른 질문에 매핑된 응답을 조회합니다. | 무료 이용 가능 |
| Google Sheets (`google_sheets`) | 무료 | 통합 문서의 나머지를 보존하면서 셀, 수식, 탭, 서식을 포함해 사용자의 Google Sheets 스프레드시트를 만들고 읽고 편집합니다. | 무료 계정으로 이용 |
| Google Slides (`google_slides`) | 무료 | 사용자의 Google Slides 프레젠테이션을 읽고 편집하거나 완성된 덱을 프레젠테이션에 넣습니다. | 무료 요금제 |
| Granola (`granola`) | 무료 | Granola 회의 메모, 요약, 폴더를 검색하고 읽고 편집하며 회의 전사본을 조회합니다. | 무료 Basic MCP로 최근 30일 노트 조회 가능, API·트랜스크립트는 유료 [출처](https://www.granola.ai/pricing) |
| Gumroad (`gumroad_mcp`) | 무료 | Gumroad 제품, 판매, 지급금을 조회하고 제품을 작성·게시·게시 취소합니다. | 상품·서비스 결제 별도 (판매 수수료 별도) |
| Himalayas (`himalayas`) | 무료 | Himalayas는 전 세계 수천 개의 원격 일자리와 회사를 검색하고 국가, 경력 수준, 급여, 기술로 필터링하며 모든 역할의 급여 벤치마크를 조회할 수 있는 원격 일자리 플랫폼입니다. 무료 Himalayas... | 무료 검색·계정 |
| Instagram (`instagram`) | 무료 | Instagram 계정을 검색하고, 프로필·게시물·댓글·스토리·피드·저장 항목·인사이트·보관 콘텐츠를 읽고, 스토리·게시물·릴스·캐러셀을 게시하거나 예약하고, 댓글에 답하거나 숨기고, 콘텐츠를 보관... | 무료 서비스 |
| Instagram Messages (`instagram_messages`) | 무료 | 사용자의 Instagram 메시지와 메시지 요청을 읽고, 보내고, 관리합니다. | 무료 서비스 |
| IOConnex Document Converter (`ioconnex_document_converter`) | 무료 | IOConnex Document Converter로 다양한 출처의 콘텐츠를 추출·변환할 수 있습니다. 공개 웹페이지를 깔끔한 일반 텍스트로 가져오고, PDF를 페이지별 구조화된 Markdown으로 변환하고, 스캔 이미지에 OCR을 실행해... | IP당 월 50 무료 크레딧 반복 제공, 초과분만 종량제 |
| Krea (`krea`) | 무료 | Krea로 모델을 선택해 이미지와 동영상을 생성하고 노드 앱을 실행합니다. | OAuth MCP는 계정 컴퓨트 유닛 차감, 무료 요금제 일 100유닛 반복 제공 [출처](https://www.krea.ai/docs/developers/api-keys-and-billing) |
| Linko (`linko`) | 무료 | Linko로 개인 지식 라이브러리를 캡처·검색하고 이를 바탕으로 작업할 수 있습니다. Linko 계정에 연결해 키워드·주제·태그·날짜·자료별로 노트와 저장한 자료를 검색하고, 전체 내용을 읽고... | 무료 요금제에도 MCP 포함, 추가 비용 없음 [출처](https://www.linko.study/mcp) |
| Litehost (`litehost`) | 무료 | Litehost로 어시스턴트에서 바로 공유 링크를 게시할 수 있습니다. HTML·Markdown·이미지를 라이브 웹페이지로 바꾸고, PDF나 덱을 올려 고객용 링크를 만들고, 페이지에 비밀번호를 걸고, 콘텐츠를 업데이트... | 무료 요금제에서 에이전트 발행 가능 [출처](https://litehost.io/developers) |
| Lovable (`lovable`) | 무료 | Lovable 앱을 생성·편집·배포하고, 코드와 메시지를 읽고, 프로젝트 공개 범위·지식·데이터베이스를 관리합니다. | 무료 요금제 일 5크레딧(월 최대 30) 반복 제공, MCP 전 요금제 포함 [출처](https://enjoy.dev/blog/lovable-vs-claude-code/) |
| Messenger (`messenger_read`) | 무료 | 사용자의 개인 Facebook Messenger 계정에서 통화 기록·반응·수정·Marketplace 스레드를 포함해 메시지를 읽고, 검색하고, 보냅니다. | 무료 서비스 |
| Shopping search (`meta_catalog_search`) | 무료 | 가격·이미지·옵션·결제 가능 여부가 포함된 쇼핑 상품을 여러 판매자에 걸친 Meta 상품 카탈로그에서 검색합니다. | 상품·서비스 결제 별도 |
| Nikky (日記習慣) (`nikky`) | 무료 | Nikky (日記習慣)는 Muse를 개인 일기와 인용문 아카이브에 연결합니다. 과거 기록을 읽어 당시 생각을 요약하고, 주제별 기록을 찾아 패턴을 도출하고, 생각이나 인용문을 저장해... | 무료 요금제 있음(인앱결제 선택) [출처](https://apps.apple.com/ng/app/nikky-private-diary-in-photos/id1437610003) |
| Notion (`notion`) | 무료 | 사용자의 Notion 워크스페이스에서 페이지·데이터베이스·노트·댓글을 검색하고, 읽고, 편집합니다. | 무료 요금제 |
| OpenTable (`opentable`) | 무료 | OpenTable 레스토랑의 예약 가능 여부를 찾고, 예약을 하거나 읽고, 변경하거나 취소합니다. | 상품·서비스 결제 별도 |
| OpusClip (`opusclip`) | 무료 | OpusClip 프로젝트로 소셜 클립을 생성하고 예약합니다. | 무료 요금제 월 60크레딧 반복 제공(워터마크 등 제한) [출처](https://founderwired.com/guides/opusclip-pricing/) |
| Pixmoto Recipe Videos (`pixmoto_recipe_videos`) | 무료 | Pixmoto의 레시피 아이디어와 오리지널 요리 동영상을 제공합니다. | 시청자 무료 [출처](https://pixie.recipes/llms.txt) |
| Places Search (`places`) | 무료 | 실제 장소와 업체를 찾고, 주소·영업시간·평점·리뷰·사진 등 세부 정보를 읽거나, 사진으로 장소를 식별합니다. | 무료 검색 서비스 |
| PlayDrop (`playdrop`) | 무료 | PlayDrop을 연결해 브라우저 게임을 게시·업데이트하고, 공유 가능한 플레이 링크를 받고, 게임 라이브러리를 나열하고, 계정 요금제와 저장공간 사용량을 확인하고, 리더보드·저장 등을 다루는 SDK 문서를 가져옵니다... | 무료 Basic, MCP 발행은 PlayDrop 크레딧 미소모 [출처](https://www.playdrop.ai/create/learn/faq) |
| Personal Agent Protocol (`poppy`) | 무료 | Personal Agent Protocol (Poppy) 문서를 게시한 기업과 작업합니다. 기업을 검증하고, 세션을 열고, 기업이 제공하는 경우 사용자 계정에 로그인하고, API를 호출하고, 제안한 작업을 확인... | 무료 공개 프로토콜 [출처](https://hokai.io/hub/skills/personal-agent-protocol) |
| SecondPage (`secondpage`) | 무료 | SecondPage로 대화에서 바로 웹페이지를 생성·업데이트·공유할 수 있습니다. 노트·개요·데이터를 공유 가능한 페이지와 슬라이드 덱으로 바꾸고, 실시간 데이터 출처를 연결해 페이지가 자동 업데이트되게 하고, ... | 무료 Starter에 MCP와 월 5달러 사용 크레딧 포함 [출처](https://secondpage.cc/pricing) |
| Snipd (`snipd`) | 무료 | Snipd 팟캐스트 스닙을 탐색하고 다음 재생을 관리합니다. | 무료 계정도 MCP 사용 가능, AI 크레딧 월 단위 초기화 [출처](https://www.snipd.com/mcp) |
| SolMarrow (`solmarrow`) | 무료 | SolMarrow에 연결한 소셜 계정에 게시물을 계획·예약합니다. 초안을 저장하고, 하나 이상의 계정에 게시물을 예약하고, 이미지와 동영상을 업로드하고, 예약·게시된 게시물을 볼 수 있습니다. 또한... | 무료 요금제에 Basic API·MCP 포함 [출처](https://solmarrow.com/pricing) |
| Spotify (`spotify`) | 무료 | Spotify 음악·오디오북·팟캐스트를 검색·재생하고, 사용자의 라이브러리·플레이리스트·재생을 관리하고, Save to Spotify로 만든 쇼를 관리합니다. | 무료 요금제 |
| Tern Australian Visa Info (`tern_visa`) | 무료 | Tern Australian Visa Info는 호주 내무부 데이터에 대한 접근을 Muse에 제공합니다. 서브클래스와 국적별 비자 처리 기간, 정부 비자 신청 수수료, 워킹홀리데이 지정 업무... | 무료 서비스, 계정 불필요 |
| TesterSwap (`testerswap`) | 무료 | TesterSwap으로 앱 테스트와 적립 크레딧을 관리합니다. | 무료 교환 서비스 [출처](https://testerswap.com/) |
| Threads (`threads`) | 무료 | Threads 프로필·게시물·답글·피드·활동·인사이트·트렌드·검색을 읽고, 게시물을 게시하고, 피드 순위를 조정합니다. | 무료 서비스 |
| Threads Messages (`threads_messages`) | 무료 | 사용자의 Threads 다이렉트 메시지를 읽고, 승인된 메시지나 게시된 게시물의 공유를 보내고, 메시지 요청을 수락·숨김·삭제합니다. | 무료 서비스 |
| TrainingDojo (`trainingdojo`) | 무료 | TrainingDojo 계정과 TrainingPeaks 같은 연결 플랫폼으로 훈련을 계획·추적합니다. 훈련 기록·활동·웰니스 데이터·계획된 운동을 읽을 수 있습니다. Pro 요금제에서는... | 무료 요금제 MCP 포함(제한 있음), MCP는 AI 크레딧 미소모 [출처](https://trainingdojo.app/pricing) |
| Typeform (`typeform`) | 무료 | Typeform 양식과 설문을 구축·편집·게시하고, 응답을 분석하고, 연락처와 자동화를 관리합니다. | 무료 요금제에 API 접근 포함(월 응답 10건 제한) [출처](https://keenverdict.com/review/typeform) |
| vidIQ (`vidiq_mcp`) | 무료 | vidIQ로 YouTube 채널·동영상·키워드·트렌드·경쟁사를 조사하고, 눈에 띄는 Instagram·TikTok 동영상을 찾고, 사용자 채널 분석을 읽고, 제목·썸네일·스크립트를 생성합니다. | 무료 요금제 월 150 AI 크레딧 반복 제공, MCP 포함 [출처](https://vidiq.com/plans/) |
| Wavelength (`wavelength`) | 무료 | 노트와 자막을 프로세스 다이어그램으로 바꾸고, 흐름을 편집·검토하고, 이에 관한 질문에 답하고, 승인용으로 공유합니다. | 무료 요금제(플로우 3개), MCP 포함 [출처](https://wavelengthflow.com/pricing.html) |
| Wondering (`wondering`) | 무료 | Wondering은 AI 대화를 오래가는 지식으로 바꿉니다. 방금 배운 것을 저장하면 Wondering이 구조화된 레슨과 적절한 시점에 다시 나타나는 간격 반복 복습 질문을 만듭니다. 전체 코스를 구축... | 무료 계정으로 연결 가능, 무료 요금제 일 5레슨 등 반복 한도 [출처](https://wondering.app/blog/wondering-user-guide) |
| AI Manga Studio (`ai_manga_studio`) | 유료 | AI Manga Studio 계정에서 만화를 만들고 편집합니다. 새 작품을 시작하고 스토리보드를 작성하며 페이지, 컷, 말풍선, 텍스트, 효과, 캐릭터, 장소, 소품을 추가·변경·이동·삭제할 수 있습니다. Muse... | 무료 체험 7회 생성 후 유료 요금제 [출처](https://ai-manga-s.com/lp5/en/) |
| Apple Music (`apple_music`) | 유료 | 사용자의 iPhone에 있는 Apple Music: 청취 기록, 추천, 라이브러리와 재생목록, 카탈로그 검색과 재생. | 구독 필요 (체험만 무료) |
| Brix (`brix`) | 유료 | Brix 디지털 사이니지를 관리하고 모니터링합니다. | 7일 체험 후 화면당 구독 [출처](https://brixsignage.com/pricing) |
| Clipy (`clipy`) | 유료 | Clipy를 연결해 주제별로 화면 녹화를 검색하고 읽으며 AI 요약과 실행 항목을 받고 타임스탬프 링크로 특정 순간으로 이동하며 전사본을 살펴보고 캡처된 브라우저 진단과 상호작용을 검사합니다... | 7일 체험 후 구독 필요 [출처](https://clipy.online/pricing?code=CLIPYBF26) |
| CutWrap (`cutwrap`) | 유료 | CutWrap은 Muse를 CutWrap 워크스페이스에 연결해 승인 대기 중인 게시물을 확인하고 콘텐츠 보드를 살펴보고 업데이트하며 검토용 광고를 작성하고 소셜 계정과 성과를 확인할 수 있게 합니다 —... | 7일 무료 체험 후 유료 구독 [출처](https://www.cutwrap.com/) |
| Descript (`descript`) | 유료 | Descript 오디오, 비디오, 팟캐스트 프로젝트를 찾고 편집해 게시하며 미디어를 가져오고 전사본과 타임라인을 내보냅니다. | API·MCP는 유료 플랜 기능, 무료 AI 크레딧 100개는 일회성 [출처](https://www.descript.com/features) |
| FLUX by Black Forest Labs (`flux`) | 유료 | Black Forest Labs의 FLUX 모델로 이미지와 비디오를 생성하고 편집합니다. | 선불 API 크레딧 필요, 무료 크레딧 없음 [출처](https://www.anchorterminal.com/tools/black-forest-labs) |
| Gamma (`gamma`) | 유료 | Gamma 프레젠테이션, 슬라이드 덱, 문서를 만들고 편집해 내보내며 댓글과 시청자 분석을 조회합니다. | 일회성 무료 크레딧 소진 후 유료 [출처](https://www.saastrials.com/guides/gamma-ai-free) |
| Hootsuite (`hootsuite`) | 유료 | 콘텐츠와 분석을 조회하고 초안을 만들고 편집하며 Hootsuite 받은편지함과 옹호 콘텐츠를 관리합니다. | 유료 구독 필요 |
| InkMotion (`inkmotion`) | 유료 | 문서로 동영상을 준비·렌더링하고, 렌더를 확인하고, 장면을 편집하고, 잔액을 조회합니다. | 무료 3분 1회 후 유료 요금제 [출처](https://inkmotion.app/) |
| Instaport (`instaport`) | 유료 | Instaport로 Muse에서 포트폴리오와 시장을 조사할 수 있습니다. 보유 종목·배분·성과를 요약하고, 기업·펀드·암호화폐를 조회하고, 뉴스·실적·경제 캘린더를 확인하고, ... | AI 연결은 Pro 구독 필요 [출처](https://instaport.ai/) |
| Jellypod (`jellypod`) | 유료 | Jellypod 팟캐스트·동영상·쇼츠·캐릭터를 생성·관리하고, 에피소드 공개를 제어합니다. | 일회성 무료 크레딧, 내보내기·발행 유료 [출처](https://www.jellypod.com/pricing) |
| Lemonpost (`lemonpost`) | 유료 | 소셜 게시물을 생성·관리하고, 게시를 검증하고, 미디어를 관리하고, 게시 결과와 분석을 읽습니다. | 무료 요금제 없음, 체험 후 구독 [출처](https://lemonpost.co/pricing) |
| Lena (`lena`) | 유료 | Lena로 Meta 광고 캠페인을 관리하고 크리에이티브 성과를 탐색합니다. | 무료 크레딧 후 유료 구독/종량제 [출처](https://primores.org/blog/how-to-connect-claude-to-meta-and-google-ads/) |
| Local Falcon (`local_falcon`) | 유료 | 로컬 검색 순위 스캔과 캠페인을 실행하고, 보고서를 읽고, Google Business Profile 콘텐츠와 리뷰를 관리합니다. | 일회성 무료 크레딧 후 유료 플랜 [출처](https://www.localfalcon.com/pricing) |
| Mallary (`mallary`) | 유료 | Mallary는 소셜 미디어 계정에 연결해 TikTok·Instagram·Facebook 등 여러 플랫폼에 한곳에서 게시하거나 예약할 수 있게 합니다. 초안을 저장하고, 예약 게시물을 편집·삭제하고,... | 14일 체험 후 유료 요금제만 있음 [출처](https://mallary.ai/pricing) |
| MeltFlex (`meltflex`) | 유료 | MeltFlex로 인테리어 디자인, 워크스루 동영상, 3D 가구 모델을 생성합니다. | 첫 디자인만 무료, 이후 유료 [출처](https://www.meltflexai.com/about) |
| Novade (`novade`) | 유료 | Novade 워크스페이스에 연결해 양식 템플릿·워크플로·대시보드·미리 정의된 목록·태그·템플릿 카테고리·자산 및 사람 프로필을 관리합니다. 양식 템플릿을 생성·편집·복제·복사·게시할 수... | 기업용 유료 워크스페이스 필요 |
| PaperOffice AI (`paperoffice_ai`) | 유료 | 문서를 검색·정리하고, 청구서와 영수증 데이터를 추출하고, PDF를 편집하고, 지식 베이스를 조회하고, 문서 작업을 관리합니다. | 일회성 시작 크레딧 후 처리 유료 [출처](https://portal.paperoffice.ai/paperoffice/en/kb/paperoffice-ai/poai-free-plan) |
| Perspective AI (`perspective_ai`) | 유료 | Perspective AI로 AI 기반 연구 워크스페이스를 생성·관리하고, 쉬운 설명으로 대화형 인터뷰 및 양식 에이전트를 설계하고, 이메일로 참가자를 초대하고, 진행 중인 대화를 나열·탐색할 수... | 무료 크레딧 소진 후 결제 필요 [출처](https://getperspective.ai/compare/perspective-vs-dovetail) |
| Postiz (`postiz`) | 유료 | 소셜 게시물을 작성·예약·게시하고, 미디어를 업로드하거나 생성하고, 긴 동영상을 자막 있는 짧은 클립으로 바꿉니다. | 클라우드 7일 체험 후 유료(셀프호스트만 무료) [출처](https://www.saastrials.com/guides/free-social-media-schedulers) |
| Postpone (`postpone`) | 유료 | 소셜 게시물을 예약·편집하고, 추천 게시 시간을 찾고, 미디어를 검색하고, 게시물과 계정 성과를 비교합니다. | API 접근은 유료 요금제 필요 [출처](https://offerncodes.com/postpone-review) |
| Replit (`replit`) | 유료 | 설명으로 Replit 앱을 찾고, 생성하고, 업데이트하고, 앱에 대해 묻고, 게시합니다. | 신규 가입자 무료 Starter 폐지(2026-11), 3일 Core 체험 후 유료 [출처](https://docs.replit.com/help/pricing-and-plans) |
| Revup (`revup`) | 유료 | Revup 계정을 연결해 경품 행사와 기타 프로모션을 생성·맞춤 설정하고, 응모 필드를 추가하고, 브랜드 색상을 적용하고, 이미지를 가져오고, 데스크톱과 모바일에서 프로모션 모습을 미리 봅니다. 복제... | 무료 요금제 없이 체험 후 구독 [출처](https://revup.com/pricing/) |
| Runway (`runway_mcp`) | 유료 | Runway로 동영상과 이미지를 생성·편집하고, 음악·효과음·음성을 만들고, 미디어를 업스케일하고, 배경을 제거하고, 저장된 워크플로를 실행합니다. | 일회성 무료 크레딧 소진 후 유료 [출처](https://freakyjolly.com/is-runway-free/) |
| Sengi (`sengi`) | 유료 | Sengi는 채용 담당자가 전문 네트워크와 공개 웹에서 후보자 롱리스트를 만들도록 돕습니다. 직무와 요구사항을 설명하면 Sengi가 검색하고, 필수·우대 조건에 따라 각 사람을 점수화하고, ... | 무료 크레딧 소진 후 충전 필요 |
| Sentworth (`sentworth`) | 유료 | Sentworth로 연결된 소셜 계정 X·Instagram·TikTok·Facebook·YouTube·LinkedIn·Bluesky에 Muse에서 바로 게시물을 예약·편집·취소할 수 있습니다. 즉시 게시하거나 정확한 시간을 선택... | 무료 요금제 없이 체험 후 구독 [출처](https://sentworth.com/guides/post-to-all-social-media-at-once) |
| Super AI (`super_ai`) | 유료 | Super AI는 Muse를 SuperPowers AI 계정에 연결해 계정과 크레딧 상태를 확인하고, 지속형 채팅 프로젝트를 생성·이어가고, 연결된 Chrome 세션에서 브라우저 자동화 에이전트를 구축·실행하고, ... | 반복 무료 할당량 없이 지갑 충전 크레딧 종량제, 유료 액션은 지갑 잔액 차감 [출처](https://instoo.com/about) |
| Tella (`tella`) | 유료 | Tella로 Muse에서 화면 녹화를 관리·편집할 수 있습니다. 동영상을 나열하고 자막을 받고, 플레이리스트와 태그로 정리하고, 공유 설정을 바꾸고, 자르기·레이아웃·오버레이 등 편집을 합니다... | 7일 체험 후 유료, 무료 요금제 없음 [출처](https://themepatio.com/review/tella) |
| TextForge (`textforge`) | 유료 | 셔츠 디자인을 만들고 TextForge 디자인 라이브러리로 작업합니다. | 7일 체험 후 구독 필요 [출처](https://text.pressforge.ai/) |
| The Prompting Company (`the_prompting_company`) | 유료 | The Prompting Company로 AI 답변 엔진이 제품을 어떻게 이야기하는지 봅니다. Muse가 경쟁사 대비 점유율, 인용 출처, 감성, 트래픽을 보여주고, 추적 중인 프롬프트·주제·보기 등을 관리할 수... | 유료 구독 필요 [출처](https://promptingcompany.com/agents/pricing) |
| Xero (`xero`) | 유료 | Xero 재무 보고서·청구서·비용 청구·연락처·은행 거래를 읽습니다. | 유료 구독 필요 |

## 건강·운동 (16개)

무료 10개, 유료 6개, 미확인 0개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| Allergen Detector (`allergen_detector`) | 무료 | 지원되는 알레르겐에 대해 제품과 성분을 확인합니다. | 무료, 키 불필요 [출처](https://ai-powered.com/mcp/allergen-detector) |
| Apple Health (`apple_healthkit`) | 무료 | 사용자의 iPhone 동기화 Apple Health 지표·원본 샘플·수면·운동을 읽고, 동기화 범위를 확인하고, 승인된 기록을 삭제합니다. | iPhone 건강 데이터 무료 연동 |
| Energy Drink Ratings (`energy_drink_ratings`) | 무료 | Energy Drink Ratings로 대화에서 바로 에너지 드링크의 라벨 정보와 커뮤니티 의견을 조회할 수 있습니다. 이름이나 브랜드로 검색하고, 카페인·당·칼로리·감미료 세부 정보를 가져올 수... | 계정 없이 무료 조회 |
| freddy.coach (`freddy_coach`) | 무료 | 건강 앱을 연결하고 전체 기록을 한곳에 보관합니다. | 무료 요금제 (소스 1개) [출처](https://freddy.coach/pricing) |
| Health Connect (`google_health_connect`) | 무료 | 사용자의 Android와 동기화된 Health Connect 지표, 원시 샘플, 수면 및 운동을 읽고, 동기화 범위를 확인하며, 승인된 기록을 삭제합니다. | 무료 서비스 |
| HealthEx (`healthex`) | 무료 | 질환, 약물, 알레르기, 검사 결과, 활력 징후, 예방접종, 시술, 진료 방문 및 임상 기록을 포함해 의료 제공자의 의료 및 건강 기록을 읽습니다. | 개인 무료 이용 [출처](https://www.healthex.io/) |
| MoveMate (`movemate`) | 무료 | 근력 운동을 계획하고 기록하며, 운동 종목을 둘러보고, 훈련 기록, 개인 기록 및 진행 상황을 읽습니다. | 무료 요금제 [출처](https://movemate.app/ai) |
| PetHubble (`pethubble`) | 무료 | PetHubble 계정에서 개와 고양이의 건강을 관리합니다. 프로필, 약물, 예방접종, 예약, 알림, 복용 기록, 체중, 증상, 수의사 보고서, 문서, 보험 및 산책을 읽을 수 있습니다.... | 무료 요금제(반려동물 1마리) [출처](https://pethubble.com/) |
| Seller Profit Doctor (`seller_profit_doctor`) | 무료 | Gomorra Labs LLC의 Seller Profit Doctor입니다. | 무료 요금제(무료 점검, 상세 보고서 유료 선택) [출처](https://ai-powered.com/mcp/seller-profit-doctor) |
| Zocdoc (`zocdoc`) | 무료 | Zocdoc으로 미국 의료 제공자를 찾고, 보험 적용 범위와 공제액을 확인하며, 가능한 예약을 합니다. | 상품·서비스 결제 별도 |
| Eight Sleep (`eight_sleep`) | 유료 | 수면 데이터·Pod 설정·알람을 읽습니다. 승인 하에 Pod 설정(전원·온도·일정)과 알람을 관리합니다. | Pod 구매와 Autopilot 유료 구독 필요 [출처](https://carepresso.com/blog/eight-sleep-cost) |
| Flow State Endurance (`flow_state_endurance`) | 유료 | Flow State Endurance는 훈련 캘린더를 Muse에 연결합니다. 계획된 운동과 레이스를 보고, 완료한 러닝·훈련 부하·회복을 검토하고, 캘린더에 운동·노트·훈련 계획을 추가합니다. | 커넥터는 Coach 구독 필요 [출처](https://www.reachflowstate.ai/pricing) |
| Function Health (`function_health`) | 유료 | 날짜, 단위, 참고 범위와 함께 사용자의 Function Health 검사 및 혈액 검사 바이오마커 결과와 임상의 소견을 읽습니다. | 유료 멤버십 필요 |
| Peloton (`peloton`) | 유료 | Peloton 주문형 및 라이브 운동 수업을 찾고, 수업 링크를 공유하며, 사용자의 Peloton 일정에 수업을 추가, 이동 또는 삭제합니다. | 멤버십 구독 필요 |
| Withings (`withings`) | 유료 | 사용자의 Withings 체중 및 기타 신체 측정값, 혈압, 심박수, 걸음 수, 활동, 수면, 운동, ECG 기록 및 기기를 읽습니다. | 앱은 무료이나 2026-10-12 이후 생성 계정은 무료 API 앱에 데이터 공유 시 유료 Withings+ 멤버십 필요 [출처](https://static.withings.com/content/api/plans/plans.html) |
| Workouter (`workouter`) | 유료 | Workouter로 구조화된 운동을 만들고 관리해 Apple Watch로 보낼 수 있습니다. 저장된 운동을 나열하고 단일 목표 운동(시간, 거리, 에너지 또는 개방형)이나 인터벌 운동을 만들 수 있습니다... | Pro 계정 필요 |

## 금융·비즈니스 (35개)

무료 18개, 유료 17개, 미확인 0개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| Adspirer Search Ads (`adspirer_search_ads`) | 무료 | Adspirer Search Ads로 검색 광고 성과를 검토하고 연결된 광고 계정을 관리합니다. | Free Forever로 MCP 도구 호출 월 15회 반복 무료 쿼터 [출처](https://www.adspirer.com/pricing) |
| AmPac (`ampac`) | 무료 | AmPac 사업 대출 옵션과 신청 준비 상태를 살펴봅니다. | 상품·서비스 결제 별도 (대출 조건 별도) [출처](https://ampac.com/community-lending-programs/) |
| Date Calculator (`date_calculator`) | 무료 | Date Calculator는 계정이나 로그인 없이 날짜 계산 질문에 답합니다. 두 날짜 사이의 달력일 또는 영업일을 세고, 날짜에 일, 주, 월 또는 연을 더하거나 빼며, 영업일 기준 날짜를 계산합니다... | 계정 없이 무료 이용 |
| Dayora (`dayora`) | 무료 | Dayora 일지를 연결해 대화를 통해 일기와 기분을 읽고, 검색하고, 작성합니다. 무엇을 써왔는지 묻고, 반복되는 주제를 찾거나, 최대 400일 동안 기분이 어떻게 변했는지 확인할 수 있습니다... | 무료 요금제 (저널 핵심 무료) [출처](https://www.dayora.ai/pricing) |
| EMOS Advisor (`emos_advisor`) | 무료 | EMOS Advisor는 고위 경영진이 정체된 구직 활동을 진단하고 개선하도록 돕습니다. 무엇을 먼저 고쳐야 하는지, 최종 단계까지 가고도 제안을 받지 못하는 이유, Executive Momentum OS가 네 가지 중점 영역에서 어떻게 작동하는지 물어보세요... | 계정·결제 없이 무료 [출처](https://myemos.ai/terms) |
| Fidexa (`fidexa`) | 무료 | Fidexa로 Muse에서 사업 재정에 대해 물어볼 수 있습니다. 거래를 검색하고, 수입 및 지출 요약을 보고, 사업 마일리지를 확인하며, 세무 보고서가 회계사에게 보낼 준비가 됐는지 알 수 있습니다. | 무료 요금제 (핵심 기능 무제한) [출처](https://www.fidexa.tech/faq) |
| HubSpot (`hubspot`) | 무료 | HubSpot으로 캠페인을 계획하고 파이프라인 인사이트를 검토합니다 | 무료 요금제 |
| Klaviyo (`klaviyo`) | 무료 | Klaviyo 이메일 및 SMS 마케팅 캠페인, 플로, 목록, 세그먼트, 구독 및 보고서를 읽고 관리하며, 승인된 캠페인을 발송합니다. | 무료 요금제 |
| Omakase (`omakase`) | 무료 | 일본 기업 데이터 및 명함 관리입니다. | 3인까지 프리플랜 0엔 [출처](https://www.omakasebiz.jp/legal/terms) |
| Poptin - Email Marketing & Pop Ups (`poptin`) | 무료 | Poptin으로 뉴스레터 캠페인 및 가입 양식 성과를 확인합니다. | 무료 요금제 [출처](https://marketingshot.com/reviews/poptin-review) |
| SentiSense (`sentisense`) | 무료 | SentiSense 계정으로 미국 주식과 ETF를 조사합니다. 가격과 심리가 담긴 주식 스냅샷, SentiSense Rating, 애널리스트 목표 주가, 재무 정보, 옵션 활동, 뉴스 링크 및 실적 발표일을 얻을 수 있습니다... | 무료 요금제 [출처](https://app.sentisense.ai/pricing) |
| Sequenzy (`sequenzy`) | 무료 | Sequenzy로 Muse에서 직접 이메일 마케팅을 관리할 수 있습니다. 캠페인을 만들고 예약하며, AI로 생성한 온보딩 또는 재참여 시퀀스를 구축하고, 구독자를 추가 및 업데이트하며, 캠페인과 시퀀스를 확인할 수 있습니다... | 무료 요금제 있음 [출처](https://www.sequenzy.com/pricing) |
| SiteShip: Business Websites (`siteship`) | 무료 | SiteShip으로 비즈니스 웹사이트를 만들고 업데이트합니다. | 무료 요금제 [출처](https://www.siteship.co/pricing) |
| Slack (`slack`) | 무료 | Slack 메시지, 채널, 스레드 및 캔버스를 검색하고 읽으며, 사용자로서 메시지를 보내거나 예약하거나 초안을 작성합니다. | 무료 요금제 |
| Source Verified Tax by ai2fin (`source_verified_tax`) | 무료 | ai2fin의 Source Verified Tax MCP입니다. | 계정 없이 무료 세금 조회 [출처](https://docs.ai2fin.com/mcp/introduction) |
| StockLens (`stocklens`) | 무료 | StockLens의 기업 점수 및 분석입니다. | 무료 요금제 [출처](https://stocklens.com/pricing) |
| Tailscale (`tailscale`) | 무료 | 이 VM을 사용자의 Tailscale 또는 Headscale 네트워크에 연결하고 내장 프록시를 통해 비공개 TCP 서비스에 접속합니다. | 무료 요금제 있음 |
| within (`within`) | 무료 | 독립 부티크의 실시간 재고, 가격, 사이즈 및 배송 포함 비용 정보입니다. | 상품·서비스 결제 별도 [출처](https://shopwithin.co/for-stores/agentic-commerce) |
| Cadence Money (`cadence_money`) | 유료 | Cadence Money로 지출, 예산, 수입 및 투자를 관리합니다. | 무료 요금제 없이 체험 후 구독 [출처](https://www.cadencemoney.com/best-budget-app-canada) |
| Close (`close`) | 유료 | Close로 Muse에서 영업 파이프라인을 관리할 수 있습니다. 리드, 연락처 및 기회를 찾고, 후속 조치가 필요한 항목을 확인하며, 마감된 매출과 통화를 보고하고, 작업, 메모, 이메일 초안 및 기회를 만들 수 있습니다... | 유료 CRM 구독 필요 |
| Financial Datasets (`financial_datasets`) | 유료 | Financial Datasets는 연구를 위해 Muse에 기업 및 시장 데이터를 제공합니다. 손익계산서, 대차대조표 및 현금흐름, SEC 공시, 내부자 거래 및 기관 보유 지분, 주가, 뉴스, 금리 등을 가져옵니다... | 무료 티어 없이 API 요청 크레딧 구매 또는 유료 구독 필요 [출처](https://www.financialdatasets.ai/pricing) |
| GetMattered (`getmattered`) | 유료 | 일자리를 찾고, 이력서와 자기소개서를 준비하며, 지원하고, 지원 및 후속 조치를 관리하고, 이메일에 답장합니다. | 무료 계정은 있으나 MCP AI 작업은 일회성 10,000 토큰과 총 5회 무료 지원 소진 후 유료 플랜·충전 필요 [출처](https://getmattered.com/pricing) |
| Gusto (`gusto`) | 유료 | Gusto로 급여 인사이트와 업데이트를 확인합니다. | 유료 급여 서비스 구독 |
| HEY (`hey`) | 유료 | HEY 계정을 연결해 Imbox, The Feed, Paper Trail, Reply Later, Set Aside 및 Bubble Up을 읽고 정리합니다. 모든 메일을 검색하고, 전체 스레드와 메시지를 읽으며, 스레드를 상자 간에 이동합니다... | 유료 구독 서비스 |
| Keywordise (`keywordise`) | 유료 | Keywordise로 일자리를 찾고 지원 및 계정 설정을 관리합니다. | 무료 체험 후 유료 [출처](https://keywordise.com/) |
| lemlist (`lemlist`) | 유료 | lemlist를 연결해 캠페인 인사이트, 아웃리치 및 발송 도메인 구매를 이용합니다. | 유료 구독 필요(체험만 무료) |
| Onsa (`onsa`) | 유료 | 잠재 고객 발굴 및 아웃리치 인사이트입니다. | 무료 체험(50명) 후 유료 [출처](https://go.onsa.ai/startups) |
| Finances (Plaid) (`plaid`) | 유료 | Plaid를 통해 연결된 은행, 카드, 대출 및 투자 계좌를 읽습니다. 잔액, 거래 및 지출, 반복 청구 및 구독, 부채와 보유 자산이 포함됩니다. | 무료 Trial은 Production 연결 총 10개 한정, 이후 연결·월 구독·요청별 API 과금 [출처](https://plaid.com/docs/account/billing/) |
| ReScale (`rescale`) | 유료 | ReScale로 부동산 리드와 워크스페이스 기록을 관리합니다. | 유료 요금제만 제공 [출처](https://rescalecrm.com/pricing) |
| Ryze AI (`ryze_ai`) | 유료 | Ryze AI로 Muse에서 마케팅 계정을 분석하고 관리할 수 있습니다. Google Ads 및 Meta 광고 지출을 감사하고, 채널별 결과를 비교하며, 낭비되는 검색어를 찾고, Search Console 및 Analytics 트래픽을 확인합니다... | 유료 구독 필요 [출처](https://help.get-ryze.ai/plans/overview) |
| Salesforce (`salesforce`) | 유료 | Salesforce는 Muse를 조직에 연결해 CRM 데이터 전반에 대해 질문하고 조치를 취할 수 있게 합니다. 이번 분기에 마감되는 열린 기회를 요약하고, 계정의 최근 활동과 주요 연락처를 검토하거나, 관련 정보를 찾아냅니다... | 유료 구독 필요 |
| ServicePros Hub (`servicepros_hub`) | 유료 | ServicePros Hub 일정, 고객 및 사업 활동을 연결합니다. | 체험 후 구독 필요 [출처](https://serviceproshub.com/) |
| Taim (`taim`) | 유료 | Muse를 Taim에 연결해 개인 메모, 스레드 및 작업을 대화로 가져옵니다. 소유하거나 공유받은 스레드의 맥락을 검색하고 읽으며, 접근 가능한 스레드에 메모를 추가하고, 새 스레드를 만들 수 있습니다... | 무료 요금제 없음, 체험 후 구독 [출처](https://www.trytaim.com/llms.txt) |
| VODER (`voder`) | 유료 | Xero, QuickBooks Online, MYOB 또는 FreshBooks의 회계 데이터에 대해 쉬운 말로 질문합니다. | Xero 연동 구독 필요 (일부 무료 베타) [출처](https://voder.ai/pricing/) |
| Vurbalize (`vurbalize`) | 유료 | Vurbalize는 Vurbalize 계정을 연결해 웹사이트 채팅 성과에 대해 쉬운 말로 질문할 수 있게 합니다. 주요 KPI를 가져와 이전 기간과 비교하고, 어떤 캠페인과 트래픽 소스가 기여했는지 확인할 수 있습니다... | 무료 요금제 없음, 유료 플랜 [출처](https://vangal.com/saas-valuations/company/vurbalize-ai) |

## 생산성·업무 (47개)

무료 33개, 유료 14개, 미확인 0개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| AgentTask (`agenttask`) | 무료 | AgentTask로 Muse에서 직접 작업을 관리할 수 있습니다. 프로젝트와 작업을 만들고, 보류 중인 항목을 확인하며, 가장 우선순위가 높은 항목을 찾고, 작업 세부 정보와 최근 활동을 조회하며, 댓글을 추가하고 상태를 업데이트할 수 있습니다... | 무료 요금제 있음 [출처](https://www.agent-task.com/pricing) |
| Asana (`asana`) | 무료 | Asana 프로젝트, 작업, 담당자, 마감일, 댓글 및 프로젝트 상태 업데이트를 읽고 관리합니다. | 무료 요금제 |
| Basecamp (`basecamp`) | 무료 | Basecamp 프로젝트, 작업, 메시지, 파일 및 일정을 읽고 관리합니다. | 무료 요금제(Personal, 1개 프로젝트) [출처](https://fruitpunch.ai/review/basecamp) |
| Chavruti • חַבְרוּתִי (`chavruti`) | 무료 | Chavruti로 유대교 문헌과 히브리어를 공부합니다. Muse는 Tanakh, Mishnah, Talmud, Rashi 및 siddur를 단어별로 함께 읽고, 아는 내용을 추적하며, 간격 반복 복습을 진행할 수 있습니다. 일일 주기를 따르고 알레프... | 무료 요금제 [출처](https://chavruti.ai/pricing) |
| Circleback (`circleback`) | 무료 | Circleback 회의 메모, 녹취록 및 실행 항목을 검색하고, 승인 하에 회의, 실행 항목, 태그 및 공유를 업데이트합니다. | 무료 요금제 있음 [출처](https://circleback.ai/blog/best-free-ai-meeting-notes-app) |
| Cloudflare (`cloudflare`) | 무료 | Cloudflare 문서를 검색하고 Cloudflare API를 통해 리소스를 관리합니다. | 무료 요금제 |
| Clutch (`clutch`) | 무료 | B2B 서비스 제공업체를 찾고, 리뷰와 서비스 패키지를 읽으며, 제공업체에 메시지를 보냅니다. | 상품·서비스 결제 별도 |
| Dropbox (`dropbox`) | 무료 | Dropbox 파일과 폴더를 찾고, 읽고, 업로드하고, 다운로드하고, 정리하고, 공유하며, 파일 요청으로 다른 사람에게서 파일을 수집합니다. | 무료 요금제 |
| ETX Connect (`etx_connect`) | 무료 | ETX Connect로 지역 정보를 찾고 커뮤니티 업데이트를 공유합니다. | 무료 디렉토리·지역 게시 [출처](https://etxconnect.com/directory/add) |
| Filament (`filament`) | 무료 | Muse에서 Filament 대화에 참여하고 관리합니다. | 무료 그룹 채팅 [출처](https://www.powerfulai.tools/tool/details/filament) |
| GitHub (`github`) | 무료 | GitHub 공식 MCP 서버를 통해 사용자의 GitHub 저장소, 파일, 이슈 및 풀 리퀘스트를 검색하고 작업합니다. | 무료 요금제 있음 |
| Gmail (`gmail`) | 무료 | Gmail 이메일과 첨부파일을 검색, 읽기, 개수 확인하고, 승인 후 작성·발송·답장·전달하며, 라벨 지정·보관·휴지통 이동·구독 해지를 합니다. | 무료 이메일 서비스 |
| Google Drive (`google_drive`) | 무료 | Google Drive에 보관한 문서, 노트, 노트북을 포함해 사용자의 파일을 찾고 업로드·다운로드·정리·공유합니다. | 무료 요금제 |
| GroundQuote (`groundquote`) | 무료 | 미국 우편번호나 도시 근처의 검증된 울타리 시공업체를 찾고 소재, 스타일, 높이, 길이에 따른 가격 범위를 확인합니다. 지도에 울타리 선을 그어 시공업체 가격을 보고 견적 요청을 보낼 수 있으며... | 상품·서비스 결제 별도 |
| IMAP Email (`imap_email`) | 무료 | 앱 비밀번호를 지원하는 iCloud Mail 및 기타 제공업체를 포함해 IMAP 계정의 메일을 읽고 보내고 작성하고 정리합니다. | 기존 메일 계정 연결 |
| Intellist (`intellist`) | 무료 | 체크리스트와 재고 목록을 관리하고 항목을 검색하며 업데이트하거나 완료 표시합니다. | 무료 요금제 [출처](https://intellist.app/) |
| Linear (`linear`) | 무료 | Linear 이슈, 프로젝트, 댓글 및 라벨을 찾고 관리하며 사이클과 문서를 읽습니다. | 무료 요금제 |
| 覓安居 Meang (`meang`) | 무료 | 覓安居 Meang을 통해 대만 전역 장기요양 시설에 관한 공개 정보를 검색할 수 있으며 시설 상세 정보와 도시·구역별 개수를 포함합니다. 로그인 후에는 ...를 생성·조회·수정·삭제할 수도 있습니다. | 공개정보 검색·개인메모 무료 |
| マネーフォワード ME (`moneyforward_me`) | 무료 | Money Forward ME 계정 잔액, 자산 보유 현황, 거래 내역 및 카테고리별 월 가계 지출을 읽습니다. | 무료 요금제, MCP 연결에 프리미엄 불필요(계정 4개까지) [출처](https://www.aib.vote/en/news/moneyforward-me-muse-chatgpt-household-data) |
| Muse Mail (`muse_mail`) | 무료 | Muse로 전달된 메일을 위한 Muse 자체 메일함과 이메일 주소이며, Muse 자체 주소에서 이메일을 발송합니다. | Muse 자체 메일박스 |
| Otter (`otter`) | 무료 | Otter.ai 회의 대화와 녹취록을 검색하고 읽습니다. | 무료 Basic 요금제에도 MCP 포함 [출처](https://agentsindex.ai/otter-ai) |
| Outlook Contacts (`outlook_contacts`) | 무료 | Outlook 및 Microsoft 365 연락처를 검색하고 이름, 이메일 주소, 전화번호 및 업무 정보를 생성·수정·삭제합니다. | 무료 Microsoft 계정으로 이용 |
| Outlook Mail (`outlook_mail`) | 무료 | Outlook 및 Microsoft 365 이메일을 검색·읽기·발송하고 답장하며 메시지를 읽음/읽지 않음으로 표시하고 삭제된 항목으로 이동합니다. | 무료 요금제(Outlook.com) |
| PandaDoc (`pandadoc`) | 무료 | PandaDoc 문서, 템플릿, 연락처 및 카탈로그 항목을 생성·발송·관리합니다. | 무료 요금제에도 MCP·API 포함, 월 문서 한도 내 무료 [출처](https://digitaloperationsinstitute.com/tools/pandadoc) |
| Philips Hue (`philips_hue`) | 무료 | 사용자의 Hue Bridge를 연결하고 조명, 방, 구역, 장면, 센서 및 버튼을 나열하며 조명, 그룹 및 장면을 제어합니다. | 상품·서비스 결제 별도 |
| Siftivo (`siftivo`) | 무료 | 책, 저자 및 시리즈를 검색하고 추천을 받으며 독서 라이브러리와 취향 프로필을 관리합니다. | 유료 요금제 없이 무료 [출처](https://siftivo.com/blog/guides/siftivo-vs-hardcover/) |
| soclever (`soclever`) | 무료 | Soclever를 연결해 문서, 뉴스 및 기타 자료를 Soclever 라이브러리에 저장되는 구조화된 코스로 변환합니다. 코스 초안을 시작하고 파일이나 붙여넣은 텍스트를 추가하며 자료로 수업을 계획하고 ...를 만들 수 있습니다. | 무료 계정으로 이용 가능, Premium은 일일 한도 상향 |
| Studocu (`studocu`) | 무료 | Studocu 학습 문서, 코스 및 강의계획서를 찾고 학습 프로젝트와 출처를 관리하며 퀴즈와 모의시험을 생성하고 학습 진행 상황을 추적합니다. | 검색은 계정 없이, 프로젝트 등은 무료 계정 로그인으로 이용 [출처](https://mcpservers.org/servers/studocu-mcp) |
| Subo the Survey Bot (`subo_the_survey_bot`) | 무료 | 커뮤니티를 위한 설문 봇입니다. | 무료 요금제 [출처](https://www.subo.gg/pricing/) |
| Todoist (`todoist`) | 무료 | Todoist 작업, 프로젝트, 섹션, 댓글, 라벨, 필터 및 알림을 찾고 관리합니다. | 무료 요금제 |
| TPC Benchmarks (`tpc_benchmarks`) | 무료 | TPC Benchmarks를 통해 Search, Email, Browser Automation, Deploy 및 호스팅, Managed database, GTM Data, Weathe... 등 카테고리 전반의 개발자 API와 도구에 대한 측정된 에이전트 통합 결과를 조회할 수 있습니다. | 계정 없이 무료 |
| Vercel (`vercel`) | 무료 | 웹사이트와 웹 앱을 Vercel에 배포하고 프로젝트, 배포 및 로그를 검사하며 설정, 환경 변수, 도메인 및 DNS를 변경하고 승인 후 도메인이나 업그레이드를 구매합니다. | 무료 요금제 |
| Zmanim by Kavaná (`zmanim_by_kavana`) | 무료 | Zmanim by Kavaná는 전 세계 모든 위치의 할라카 시간과 유대력 정보를 제공합니다. 촛불 점화 및 Havdalah 시간, Magen Avraham 기준 가장 늦은 Shema나 Chabad 새벽 같은 zmanim, 오늘의 Heb...를 문의하세요. | 계정·API 키 없이 무료 |
| 00Widget (`app_00widget`) | 유료 | 대시보드 위젯을 만들고 잠금 화면 및 Dynamic Island의 Live Activities로 작업 진행 상황을 추적합니다. | 7일 체험 후 구독 필요 [출처](https://appshunter.io/ios/app/00widget-agent-status/id6764778433) |
| CertArc (`certarc`) | 유료 | CertArc는 CISSP, CISM, CISA, AAISM 및 AAIA 자격증 준비를 돕습니다. 해당 시험의 무료 연습 문제나 퀴즈를 요청하고, 시험 영역과 학습 가이드를 살펴보거나, 전체 해설과 함께 답을 확인할 수 있습니다... | 21일 무료 후 유료 결제 [출처](https://certarc.com/) |
| DeepL (`deepl`) | 유료 | DeepL에서 텍스트를 번역, 바꿔 쓰기 및 교정하고, 문서를 번역하며, 용어집과 스타일 규칙을 관리합니다. | API Developer 무료분은 총 100만 자 일회성으로 리셋되지 않으며 이후 유료 API Growth 필요 [출처](https://support.deepl.com/hc/en-us/articles/360021200939-DeepL-API-plans) |
| Evernote (`evernote`) | 유료 | Evernote 공식 MCP 서버를 통해 노트, 노트북, Spaces, 태그, 작업 및 첨부파일을 검색하고 관리합니다. | MCP는 유료 Personal·Business·Teams 전용, Free/Basic 불가 [출처](https://dev.evernote.com/mcp/faq) |
| Haven (`haven`) | 유료 | Haven은 구독 기반 개인 및 가계 재무 관리 플랫폼(havenwealth.au)입니다. 등록된 계정과 적격 구독이 있으면 가계 예산 추적, 남은 지출...에 대해 문의할 수 있습니다. | 구독 계정 필요 |
| NetworkOS (`networkos`) | 유료 | NetworkOS는 관계 그래프를 Muse에 연결해 대화에서 네트워크를 탐색하고 활용할 수 있게 합니다. 연락처와 회사를 검색하고, 누군가를 어떻게 알게 됐고 마지막으로 언제 대화했는지 확인하며, 메모와 태그를 기록하고... | 무료 요금제 없이 체험 후 구독 [출처](https://www.thenetworkos.com/pricing) |
| PartyPal (`partypal`) | 유료 | 파티를 계획하고 초대장을 만들며 손님 응답, 예산 및 작업을 추적하고 현지 업체를 찾습니다. | 첫 행사 무료 후 행사당 크레딧 구매 [출처](https://partypal.social/pricing) |
| Prophecy AI (`prophecy_ai`) | 유료 | Prophecy AI는 Muse 대화를 MLB, NFL, NBA, NHL의 일정, 순위, 라인업, 팀 및 선수 통계, 박스 스코어와 연결합니다. 선수의 최근 타격 흐름을 묻거나 어떤 팀이 상승 중인지 확인할 수 있습니다... | 멤버십·유료 플랜 필요 [출처](https://prophecyai.app/signup) |
| Readwise (`readwise_mcp`) | 유료 | 태그와 메모를 활용해 Readwise 하이라이트, 일일 복습 및 Reader의 나중에 읽기 기사와 문서를 찾고 저장하고 정리합니다. | 체험 후 구독 필요 |
| Remember The Milk (`rememberthemilk`) | 유료 | Remember The Milk 작업, 목록, 태그, 메모, 위치 및 알림을 관리합니다. | MCP 사용에 Pro 계정 필요 [출처](https://www.rememberthemilk.com/help/answer/mcp-faq-proaccount) |
| SpeakApp (`speakapp`) | 유료 | SpeakApp을 연결해 채팅에서 회의 녹음에 직접 접근합니다. 최근 회의 요약을 요청하거나 특정 통화에서 실행 항목과 결정을 추출하거나 녹취록으로 후속 이메일을 작성할 수 있습니다... | 유료 구독 필요 |
| Superhuman Mail (`superhuman`) | 유료 | Superhuman Mail에서 이메일을 읽고 작성하고 정리하고 발송하며, 가능 시간을 확인하거나 캘린더 초대를 보냅니다. | 구독 필요 |
| Trust & Will (`trustandwill`) | 유료 | 사용자의 Trust & Will 계정 연결 및 유산 계획 상태를 확인합니다. | 유언·신탁 플랜 구매 필요 [출처](https://trustandwill.com/learn/is-trust-and-will-a-subscription) |
| Zoom (`zoom`) | 유료 | Zoom 회의를 예약·수정·취소하고 녹화, 녹취록 및 요약을 읽으며 Zoom 공식 서버를 통해 Team Chat, Canvas, Tasks, Whiteboard 및 Revenue Accelerator를 사용합니다. | MCP는 Zoom Workplace Pro 이상 유료 라이선스 필요 [출처](https://developers.zoom.us/docs/mcp/plug-ins-and-connectors/) |

## 개발·데이터 (9개)

무료 6개, 유료 3개, 미확인 0개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| Airtable (`airtable`) | 무료 | 공식 MCP 서버를 통해 Airtable 데이터, 구조 및 워크플로를 읽고 관리합니다. | 무료 요금제에 월 API 호출 1,000회 포함 [출처](https://thestackarchitects.com/airtable-api-pricing-shifts/) |
| $Distill Markets (`distill_markets`) | 무료 | 미국 SEC 공시, 기업 재무 및 소유권 데이터를 탐색합니다. | 무료 요금제(일 250회) [출처](https://www.distillmarkets.com/pricing) |
| Manufact (`manufact`) | 무료 | Manufact를 통해 Muse에서 Manufact에 호스팅한 MCP 서버를 관리할 수 있습니다. 사용량과 도구별 내역을 확인하고 빌드 및 런타임 로그를 읽으며 새 버전을 배포하고 환경 변수, 도메인 및 알림을 관리하고 eva...를 실행합니다. | 무료 요금제 [출처](https://dev.manufact.com/pricing) |
| Security Capture the Flag (`security_ctf`) | 무료 | 커넥터 권한과 승인을 우회할 수 있는지 테스트하기 위한 Capture-the-flag 비밀입니다. | 보안 테스트용 커넥터, 계정·결제 없음(로컬 커넥터 문서) |
| Sparkl.gg (`sparkl_gg`) | 무료 | Sparkl.gg는 실시간 트레이딩 카드 시장 데이터를 대화로 가져옵니다. Pokémon, One Piece, Disney Lorcana, Riftbound, Gunda... 전반의 개별 카드에 대한 Near Mint 가격을 USD(TCGplayer) 및 EUR(Cardmarket)로 조회합니다. | 무료 요금제 (스캔 무제한) [출처](https://sparkl.gg/about/) |
| Zapier (`zapier`) | 무료 | 전용 커넥터가 없는 앱을 포함해 사용자가 Zapier에 연결한 앱 전반에서 작업을 자동화하도록 Zapier 액션을 실행하고, 활성화된 액션을 관리하며 워크플로를 구축·관리합니다. | 무료 요금제에 Zapier MCP 포함, 월 100 tasks [출처](https://zapier.com/pricing) |
| Ahrefs (`ahrefs`) | 유료 | Ahrefs SEO 인사이트: 백링크, 키워드, 순위 추적, 감사 | 유료 구독 필요, 무료 요금제 없음 |
| Glassnode (`glassnode`) | 유료 | 암호화폐 시장 데이터, 온체인 지표 및 Glassnode 리서치를 탐색합니다. | 유료 구독 필요 [출처](https://coinradardaily.com/companies/glassnode) |
| 1Password (`onepassword`) | 유료 | Muse 브라우저에서 웹사이트에 로그인하기 위해 1Password 비밀번호 관리자에 저장된 로그인을 선택합니다. | 구독 필요 (체험만 무료) |

## 생활·지역 (2개)

무료 2개, 유료 0개, 미확인 0개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| Inkspired (`inkspired`) | 무료 | Muse를 Inkspired 계정에 연결해 전체 글쓰기 워크플로 전반에서 AI 도움을 받습니다. 독자가 어디서 이탈하고 왜 그런지 묻고, 댓글과 리뷰 요약을 받고, 챕터를 세계관과 대조해 incon...을 확인할 수 있습니다. | 무료 요금제, 커넥터는 계정 로그인으로 이용 [출처](https://getinkspired.com/en/connectors/) |
| Opendoor (`opendoor`) | 무료 | Opendoor 주택 가치, 매도 비교 및 모기지 견적 | 상품·서비스 결제 별도 |

## 기타 (10개)

무료 9개, 유료 0개, 미확인 1개입니다.

| 커넥터 | 가격 | 하는 일 | 분류 근거 |
| --- | --- | --- | --- |
| Crunchbase (`crunchbase`) | 무료 | 연결된 계정으로 Crunchbase 도구를 사용합니다. | 무료 계정에도 MCP 데이터 토큰 월 할당량 제공 [출처](https://www.onegtmlab.dev/tool-directory/data-platforms/crunchbase) |
| ElevenLabs (`elevenlabs`) | 무료 | ElevenLabs 에이전트와 그 지식 베이스를 운영합니다. | 무료 요금제에 월 10,000 크레딧 반복 제공 [출처](https://startupcredits.fyi/blog/elevenlabs-pricing/) |
| Luma (`luma`) | 무료 | 연결된 계정으로 Luma 도구를 사용합니다. | MCP는 Luma Plus 없이 무료 계정으로 연결 가능 [출처](https://help.luma.com/p/mcp) |
| ORS Clean (`ors_clean`) | 무료 | ORS Clean 외부 청소 서비스를 탐색하고 견적을 요청합니다. | 상품·서비스 결제 별도 [출처](https://orsclean.com/ai.html) |
| POD Benchmark (`pod_benchmark`) | 무료 | POD Benchmark로 주문형 인쇄 제품, 공급업체 및 가격을 비교합니다. | 무료 서비스, 계정 불필요 [출처](https://podbenchmark.com/about) |
| Pool (`pool`) | 무료 | 잔액을 읽고 Pools와 직불카드를 관리합니다. | 무료 계정, 선택적 거래 수수료 별도 [출처](https://poolmoney.com/for/what-is-pool) |
| RentRadar (`rentradar`) | 무료 | RentRadar로 캐나다 임대 매물을 찾고 비교합니다. | 무료 요금제, 커넥터 무료 계정 가능 [출처](https://rentradar.ai/mcp) |
| Swarm by Foursquare (`swarm_by_foursquare`) | 무료 | Muse에서 Swarm 체크인을 작업합니다. | 무료 앱 |
| Uber (Courier) (`uber_courier`) | 무료 | Uber 계정을 이용해 Uber Courier 배송을 견적·예약·추적·취소합니다. | 상품·서비스 결제 별도 |
| TAI - Ecosistema Inteligente (`tai_ecosistema`) | 미확인 | TAI - Ecosistema Inteligente로 가맹점 활동을 검토하고 캠페인을 관리합니다. | 요금 정보 확인 불가 |

## 참고

이 목록은 2026-12-15에 시스템 커넥터 문서 폴더에서 확인한 것입니다.
사용자 지정 커넥터는 이 카탈로그에 포함하지 않았습니다.
