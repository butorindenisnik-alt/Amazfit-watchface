# DEAL_ГНБ — Amazfit Balance 2

## v1.1.15 — корректное отображение заряда батареи

- [Установочный пакет v1.1.15](releases/DEAL_GNB_Balance2_Official_1.1.15.zpk)
- [Превью основного экрана](previews/DEAL_GNB_v1.1.15_background.png)
- [Превью AOD](previews/DEAL_GNB_v1.1.15_aod.png)

Developer Mode QR:
`zpkd1://raw.githubusercontent.com/butorindenisnik-alt/Amazfit-watchface/main/releases/DEAL_GNB_Balance2_Official_1.1.15.zpk`

### Изменения

- Заряд батареи на основном экране теперь берётся из системного `ui.data_type.BATTERY` через `TEXT_IMG`, без кешируемого значения из JavaScript-датчика. Это должно устранить зависшие `100%`.
- Знак `%` и белые цифры сохранены в прежней нижней левой области.
- Основная графика не изменена, время в основном режиме и AOD продолжает отображаться системным `IMG_TIME`.
- Сохранены AOD с жёлтыми датой и температурой из Zepp, а также все зоны касания.

### Проверка на часах

После установки сравните процент на циферблате с системной шторкой. Проверьте обновление процента после небольшой разрядки и повторного подключения зарядного устройства. Успешная сборка в GitHub не заменяет проверку на физическом Amazfit Balance 2.


## ЭкоТех v1.0.7 — исправление отображения заряда

- [Скачать ZPK v1.0.7](releases/ECOTECH_Balance2_Official_1.0.7.zpk)
- [Превью основного экрана](previews/ECOTECH_Balance2_1.0.7_normal.png)
- [Превью AOD](previews/ECOTECH_Balance2_1.0.7_aod.png)

Developer Mode QR:
`zpkd1://raw.githubusercontent.com/butorindenisnik-alt/Amazfit-watchface/main/releases/ECOTECH_Balance2_Official_1.0.7.zpk`

Обновление v1.0.7: системный `ui.data_type.BATTERY` вместо старого JavaScript-датчика, который мог показывать 100% при фактической разрядке. Внешний вид, системные часы и AOD не меняются. Нужно проверить фактическое обновление процента на Amazfit Balance 2.


## ЭкоТех для Amazfit Balance 3 — v1.0.8

- [Скачать ZPK v1.0.8](releases/ECOTECH_Balance3_Official_1.0.8.zpk)
- [Превью основного экрана](previews/ECOTECH_Balance3_1.0.8_normal.png)
- [Превью AOD](previews/ECOTECH_Balance3_1.0.8_aod.png)

Developer Mode QR:
`zpkd1://raw.githubusercontent.com/butorindenisnik-alt/Amazfit-watchface/main/releases/ECOTECH_Balance3_Official_1.0.8.zpk`

Это отдельный пакет только для Balance 3 (deviceSource 11141376/11141377/11141379, 480×480, API_LEVEL 4.4). Он сохраняет оформление v1.0.7 и системный индикатор батареи; работу на физических Balance 3 нужно подтвердить после установки.
