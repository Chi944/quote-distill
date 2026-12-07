"""Write out-of-distribution set B: 30 more hand-written quotations and their labels (docs/ood.md).

    python data/ood-b/author.py        # writes oodb-NN.doc.txt, oodb-NN.label.json and manifest.json here
    python -m quote_distill.checks data/ood-b

Written on 2026-12-07, after the payment-terms decoder fix and before any retraining for it, so that a retrained
student can be checked on quotations nobody has tuned against. Same rules as set A (data/ood/author.py, whose label
helpers this script reuses): new layouts and wording, labels written as the printed raw text, values derived by the
schema's rules, and the checker verifies every raw and every total. Everything is fictional. Never used for training
or prompt tuning.
"""

import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("ood_a_author", HERE.parent / "ood" / "author.py")
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)
item, ddisc, label = A.item, A.ddisc, A.label

DOCS = []


def doc(id_, locale, layout, hard_cases, body, lab):
    DOCS.append((id_, locale, layout, hard_cases, body.strip("\n") + "\n", lab))


# ---------------------------------------------------------------- Singapore

doc("oodb-01", "SG", "WhatsApp-style chat transcript", ["prices spread over several messages", "terms in a chat line"], """
[2/12/2026, 10:14] Kelvin (Brightwave Aircon Services): Hi boss, quotation for the office units as promised
[2/12/2026, 10:14] Kelvin (Brightwave Aircon Services): Ref BWA-2212
[2/12/2026, 10:15] Kelvin (Brightwave Aircon Services): Supply & install 2.5hp wall-mounted unit x 2 sets @ $1,180.00 = $2,360.00
[2/12/2026, 10:15] Kelvin (Brightwave Aircon Services): Chemical wash x 6 units @ $42.50 = $255.00
[2/12/2026, 10:16] Kelvin (Brightwave Aircon Services): Copper piping and trunking 1 lot $260.00
[2/12/2026, 10:16] Kelvin (Brightwave Aircon Services): Before GST $2,875.00, GST 9% $258.75, all-in $3,133.75
[2/12/2026, 10:17] Kelvin (Brightwave Aircon Services): Price good for 14 days. Pay by PayNow after installation ok?
""", label("Brightwave Aircon Services", "BWA-2212", ("2/12/2026", "2026-12-02"), None, [
    A.item("Supply & install 2.5hp wall-mounted unit", "2", "sets", "$1,180.00", "$2,360.00"),
    A.item("Chemical wash", "6", "units", "$42.50", "$255.00"),
    A.item("Copper piping and trunking", "1", "lot", "$260.00", "$260.00"),
], "$2,875.00", "$3,133.75", ("exclusive", "9%", "$258.75"), validity=("good for 14 days", "P14D"),
    payment="Pay by PayNow after installation"))

doc("oodb-02", "SG", "menu-style catering quote with a loyalty discount", ["per-head prices", "discount named as a loyalty rebate"], """
SPICE ROUTE KITCHEN LLP
Catering Quotation No. SRK-C-0917
Event date: 19 Dec 2026        Quote date: 01 Dec 2026

Buffet set B (min. 40 pax) ............ 40 pcs  x  S$18.90  =  S$756.00
Bottled drinks ........................ 40 pcs  x  S$3.20   =  S$128.00
Delivery, setup and collection ........ 1 lot                 S$150.00

                                    Food & drinks:  S$1,034.00
                         Returning-client rebate 5%:  -S$51.70
                                      GST (9%):     S$88.41
                                   Please pay:  S$1,070.71

Confirm 7 days before the event. 30% deposit to confirm, remainder on the event day.
""", label("SPICE ROUTE KITCHEN LLP", "SRK-C-0917", ("01 Dec 2026", "2026-12-01"), "S$", [
    item("Buffet set B (min. 40 pax)", "40", "pcs", "S$18.90", "S$756.00"),
    item("Bottled drinks", "40", "pcs", "S$3.20", "S$128.00"),
    item("Delivery, setup and collection", "1", "lot", None, "S$150.00"),
], "S$1,034.00", "S$1,070.71", ("exclusive", "9%", "S$88.41"),
    discounts=[ddisc("Returning-client rebate 5%", "percent", "5%", "S$51.70")],
    payment="30% deposit to confirm, remainder on the event day."))

doc("oodb-03", "SG", "IT hardware quote with a line discount and remarks block",
    ["discount inside a row", "remarks paragraph holds validity and terms"], """
Kaiyo Systems Pte. Ltd.  |  www.kaiyo-sys.example
QUOTE  Q-KS-26-4410
Date: Tue, 01 Dec 2026
Attn: Procurement, Harbourline Logistics

#  Part                                  Qty   Unit price   Disc.   Amount (SGD)
1  24-port PoE network switch             12      96.00        -      1,152.00
2  Rack-mount UPS 3kVA                     3     455.00      10%      1,228.50

                                              Subtotal      2,380.50
                                              GST 9%          214.25
                                              Total SGD     2,594.75

Remarks: Lead time 2 weeks. Quotation valid 30 days. Payment within 30 days of invoice date. Prices exclude onsite configuration.
""", label("Kaiyo Systems Pte. Ltd.", "Q-KS-26-4410", ("Tue, 01 Dec 2026", "2026-12-01"), "SGD", [
    item("24-port PoE network switch", "12", None, "96.00", "1,152.00"),
    item("Rack-mount UPS 3kVA", "3", None, "455.00", "1,228.50", ("percent", "10%")),
], "2,380.50", "2,594.75", ("exclusive", "9%", "214.25"), validity=("valid 30 days", "P30D"),
    payment="Payment within 30 days of invoice date."))

doc("oodb-04", "SG", "renovation package with GST included", ["GST-inclusive prices", "GST shown only as 'includes'"], """
Homecraft Renovation & Interior
Package quotation HRI/2026/118
Date: 3 December 2026

Kitchen cabinet package (top and bottom, quartz top)      1 set     $3,850.00
Feature wall panelling                                    8 sqm       $210.00 per sqm      $1,680.00

Total payable: $5,530.00 (inclusive of 9% GST of $456.61)

This quotation is valid until 31 December 2026.
Progress payments: 40% on signing, 50% on carpentry delivery, 10% on handover.
""", label("Homecraft Renovation & Interior", "HRI/2026/118", ("3 December 2026", "2026-12-03"), None, [
    item("Kitchen cabinet package (top and bottom, quartz top)", "1", "set", None, "$3,850.00"),
    item("Feature wall panelling", "8", "sqm", "$210.00", "$1,680.00"),
], None, "$5,530.00", ("inclusive", "9%", "$456.61"), validity=("valid until 31 December 2026", "2026-12-31"),
    payment="Progress payments: 40% on signing, 50% on carpentry delivery, 10% on handover."))

doc("oodb-05", "SG", "printing order form with quantity breaks", ["form with filled-in blanks", "no payment terms printed"], """
Inkline Digital Press
ORDER CONFIRMATION / QUOTE
No.: IDP 30881          Date: 04/12/2026

Name cards, 350gsm matt, double-sided ...... qty 150 boxes .... @ 2.35 .... 352.50
Spot UV upgrade ............................ qty 150 boxes .... @ 0.85 .... 127.50
Design adjustments (flat) ................................................. 95.00

Sub-total 575.00   +   GST 9% 51.75   =   626.75 (Singapore dollars)

Artwork proof will be emailed for approval.
""", label("Inkline Digital Press", "IDP 30881", ("04/12/2026", "2026-12-04"), "Singapore dollars", [
    item("Name cards, 350gsm matt, double-sided", "150", "boxes", "2.35", "352.50"),
    item("Spot UV upgrade", "150", "boxes", "0.85", "127.50"),
    item("Design adjustments", None, "flat", None, "95.00"),
], "575.00", "626.75", ("exclusive", "9%", "51.75")))

doc("oodb-06", "SG", "event equipment hire with a fixed goodwill discount",
    ["discount as a fixed amount", "terms and validity on one line"], """
STAGEPOINT EVENTS PTE LTD — Hire Quote
Quote ref: SPE-H-7731 | 30 Nov 2026 | Currency: S$

Item                                   Days   Rate/day     Amount
LED video wall 3x2m                      3      640.00    1,920.00
Wireless handheld mic                   24       38.00      912.00

Sum                                                     2,832.00
Goodwill discount                                        -120.00
GST 9%                                                    244.08
Grand total                                             2,956.08

Valid 10 days. Full payment 3 days before the event.
""", label("STAGEPOINT EVENTS PTE LTD", "SPE-H-7731", ("30 Nov 2026", "2026-11-30"), "S$", [
    item("LED video wall 3x2m", "3", None, "640.00", "1,920.00"),
    item("Wireless handheld mic", "24", None, "38.00", "912.00"),
], "2,832.00", "2,956.08", ("exclusive", "9%", "244.08"),
    discounts=[ddisc("Goodwill discount", "amount", None, "120.00")],
    validity=("Valid 10 days", "P10D"), payment="Full payment 3 days before the event."))

# ---------------------------------------------------------------- Australia

doc("oodb-07", "AU", "fencing contractor quote, metres and a site visit",
    ["linear metres", "terms written as a sentence beside validity"], """
Boundary Line Fencing — ABN 51 824 600 193
Quote #BLF-1046                                  Date 01/12/2026
Customer: R. Tanaka, 14 Wattle Crescent

Supply and install 1.8m Colorbond fence        85 lm   @ $64.20     $5,457.00
Plinth (sleeper) under fence                   85 lm   @ $12.50     $1,062.50
Removal and disposal of old paling fence        1 lot              $480.00

Subtotal (ex GST)                                                  $6,999.50
GST                                                                  $699.95
TOTAL (inc GST)                                                    $7,699.45

Quote holds for 30 days. Payment due on completion, by bank transfer.
""", label("Boundary Line Fencing", "BLF-1046", ("01/12/2026", "2026-12-01"), None, [
    item("Supply and install 1.8m Colorbond fence", "85", "lm", "$64.20", "$5,457.00"),
    item("Plinth (sleeper) under fence", "85", "lm", "$12.50", "$1,062.50"),
    item("Removal and disposal of old paling fence", "1", "lot", None, "$480.00"),
], "$6,999.50", "$7,699.45", ("exclusive", None, "$699.95"), validity=("holds for 30 days", "P30D"),
    payment="Payment due on completion, by bank transfer."))

doc("oodb-08", "AU", "online store quote, prices include GST", ["prices inc. GST", "cart-style list"], """
Your saved quote from Southern Cross Office Supply
Quote QTE-889021 · created 2 Dec 2026 · prices in AUD, GST inclusive

> Ergonomic mesh task chair (black)
  6 x $1249.00 = $7494.00
> Adjustable monitor arm, dual
  6 x $89.00 = $534.00

Order total: $8028.00
Includes GST: $729.82

This quote expires in 7 days. Pay by credit card or PayPal at checkout.
""", label("Southern Cross Office Supply", "QTE-889021", ("2 Dec 2026", "2026-12-02"), "AUD", [
    item("Ergonomic mesh task chair (black)", "6", None, "$1249.00", "$7494.00"),
    item("Adjustable monitor arm, dual", "6", None, "$89.00", "$534.00"),
], None, "$8028.00", ("inclusive", None, "$729.82"), validity=("expires in 7 days", "P7D"),
    payment="Pay by credit card or PayPal at checkout."))

doc("oodb-09", "AU", "tree surgeon email, hours and a skip bin", ["hourly rate", "no quote number"], """
From: Gumleaf Arborists
Sent: 3 December 2026

G'day Sarah,

Following our look at the backyard, our price for the work is:

- Crew of two with climbing gear: 14 hours at $165.00 per hour = $2,310.00
- Stump grinding and green waste removal: $720.00

That comes to $3,030.00 plus GST of $303.00, so $3,333.00 all up.

We can hold this price for 60 days. Invoice is payable 7 days from the job date.

Cheers,
Matt — Gumleaf Arborists Pty Ltd
""", label("Gumleaf Arborists Pty Ltd", None, ("3 December 2026", "2026-12-03"), None, [
    item("Crew of two with climbing gear", "14", "hours", "$165.00", "$2,310.00"),
    item("Stump grinding and green waste removal", None, None, None, "$720.00"),
], "$3,030.00", "$3,333.00", ("exclusive", None, "$303.00"), validity=("hold this price for 60 days", "P60D"),
    payment="Invoice is payable 7 days from the job date."))

doc("oodb-10", "AU", "hardware trade counter quote with account discount",
    ["trade discount percentage", "terms in a footer with account code"], """
TIMBERTOWN TRADE CENTRE
Trade Quote TQ-55219      Date: Fri, 04 Dec 2026      Account: BUILD-0442

CODE      DESCRIPTION                          QTY   UOM    PRICE     EXT
TT-9012   90x45 MGP10 pine, 2.4m              220   ea      4.15    913.00
TT-3310   Plasterboard 10mm 2400x1200          30   sht    18.60    558.00
TT-0007   Delivery to site (per drop)            4   ea     75.00    300.00

                                    Goods total       1,771.00
                                    Trade discount 3%   -53.13
                                    GST 10%            171.79
                                    Amount due       1,889.66

Account terms: 30 days end of month. Prices firm for 14 days.
""", label("TIMBERTOWN TRADE CENTRE", "TQ-55219", ("Fri, 04 Dec 2026", "2026-12-04"), None, [
    item("90x45 MGP10 pine, 2.4m", "220", "ea", "4.15", "913.00"),
    item("Plasterboard 10mm 2400x1200", "30", "sht", "18.60", "558.00"),
    item("Delivery to site (per drop)", "4", "ea", "75.00", "300.00"),
], "1,771.00", "1,889.66", ("exclusive", "10%", "171.79"),
    discounts=[ddisc("Trade discount 3%", "percent", "3%", "53.13")],
    validity=("firm for 14 days", "P14D"), payment="30 days end of month"))

doc("oodb-11", "AU", "physio clinic equipment quote with a line discount",
    ["percentage off one row", "terms with an early-payment condition"], """
Kinetic Rehab Equipment Pty Ltd
Proposal KRE-P-2026-311          2 December 2026
Prepared for: Northside Physiotherapy

Treatment table, electric 3-section   5 units   $980.00   less 15%   $4,165.00
Table covers, washable                5 units   $140.00              $700.00

Sub total      $4,865.00
GST            $486.50
Total          $5,351.50 AUD

Valid for 45 days from the proposal date.
Terms: strictly 14 days; 2% may be deducted if settled within 7 days.
""", label("Kinetic Rehab Equipment Pty Ltd", "KRE-P-2026-311", ("2 December 2026", "2026-12-02"), "AUD", [
    item("Treatment table, electric 3-section", "5", "units", "$980.00", "$4,165.00", ("percent", "15%")),
    item("Table covers, washable", "5", "units", "$140.00", "$700.00"),
], "$4,865.00", "$5,351.50", ("exclusive", None, "$486.50"), validity=("Valid for 45 days", "P45D"),
    payment="strictly 14 days; 2% may be deducted if settled within 7 days."))

doc("oodb-12", "AU", "solar battery quote with a rebate note and no validity",
    ["no validity printed", "rebate mentioned but not deducted"], """
BRIGHTSIDE ENERGY
Battery upgrade quote BE-Q-0876 — 30/11/2026

2 x 10kWh home battery modules @ $2,450.00 ......... $4,900.00
16 x hours installation labour @ $58.75 ............. $940.00

Net price $5,840.00 + GST $584.00 = $6,424.00

You may be eligible for a state battery rebate; it is not included above.
A $500 deposit secures your install date, with the balance due on commissioning.
""", label("BRIGHTSIDE ENERGY", "BE-Q-0876", ("30/11/2026", "2026-11-30"), None, [
    item("10kWh home battery modules", "2", None, "$2,450.00", "$4,900.00"),
    item("installation labour", "16", "hours", "$58.75", "$940.00"),
], "$5,840.00", "$6,424.00", ("exclusive", None, "$584.00"),
    payment="A $500 deposit secures your install date, with the balance due on commissioning."))

# ---------------------------------------------------------------- New Zealand

doc("oodb-13", "NZ", "landscaping quote with plants in rows", ["plants as items", "terms preceded by 'Payment'"], """
Kōwhai Gardens & Landscapes
Quote no. KGL-6620
Date: 1 December 2026

Native hedge planting — griselinia 1.5L    36 ea    $48.50    $1,746.00
Bark mulch, bagged                         12 bags  $22.00      $264.00
Labour, planting and tidy-up                1 lot              $350.00

Subtotal excl. GST    $2,360.00
GST 15%                 $354.00
Total incl. GST       $2,714.00

Payment on completion of the job. Quote valid 30 days.
""", label("Kōwhai Gardens & Landscapes", "KGL-6620", ("1 December 2026", "2026-12-01"), None, [
    item("Native hedge planting — griselinia 1.5L", "36", "ea", "$48.50", "$1,746.00"),
    item("Bark mulch, bagged", "12", "bags", "$22.00", "$264.00"),
    item("Labour, planting and tidy-up", "1", "lot", None, "$350.00"),
], "$2,360.00", "$2,714.00", ("exclusive", "15%", "$354.00"), validity=("valid 30 days", "P30D"),
    payment="Payment on completion of the job."))

doc("oodb-14", "NZ", "boat cover quote, single item, GST inclusive", ["one line only", "inclusive GST stated after the total"], """
Harbourside Canvas Co.
QUOTE HC-2311 — 02/12/2026

To make and fit custom boat covers (UV-stabilised acrylic), 4 sets at $1,695.00 each.

Price: NZ$6,780.00 incl. GST (GST component $884.35)

Valid for 21 days. Half up front, half on fitting.
""", label("Harbourside Canvas Co.", "HC-2311", ("02/12/2026", "2026-12-02"), "NZ$", [
    item("custom boat covers (UV-stabilised acrylic)", "4", "sets", "$1,695.00", None),
], None, "6,780.00", ("inclusive", None, "$884.35"), validity=("Valid for 21 days", "P21D"),
    payment="Half up front, half on fitting."))

doc("oodb-15", "NZ", "school uniform order with a bulk discount", ["bulk discount percentage", "no validity"], """
Tūī Uniforms Ltd — QUOTE TU-Q-1288
Prepared 3 Dec 2026 for Riverbend School PTA

Description                    Qty       Each       Line
Embroidered polo shirt          60      27.40    1,644.00
Rain jacket, navy                2     385.00      770.00

Subtotal                                         2,414.00
Bulk order discount (10%)                         -241.40
GST @ 15%                                          325.89
TOTAL NZD                                        2,498.49

Payment terms: 20th of the month following invoice.
""", label("Tūī Uniforms Ltd", "TU-Q-1288", ("3 Dec 2026", "2026-12-03"), "NZD", [
    item("Embroidered polo shirt", "60", None, "27.40", "1,644.00"),
    item("Rain jacket, navy", "2", None, "385.00", "770.00"),
], "2,414.00", "2,498.49", ("exclusive", "15%", "325.89"),
    discounts=[ddisc("Bulk order discount (10%)", "percent", "10%", "241.40")],
    payment="20th of the month following invoice."))

doc("oodb-16", "NZ", "vet clinic supplies with a supplier code column", ["code column first", "terms in brackets"], """
PUKEKO VET SUPPLIES
Quotation PVS-04417          Date: Tue, 01 Dec 2026
For: Hillcrest Animal Clinic

[PV-221] Surgical drape pack ........ 9 packs @ 132.00 = 1,188.00
[PV-118] Exam gloves, nitrile M ..... 9 boxes @ 46.80 = 421.20
[FRT]    Freight, North Island ................... 210.00

Total before GST 1,819.20 / GST 272.88 / Total 2,092.08 (New Zealand dollars)

(Terms: net 20 days. Quotation open for 30 days.)
""", label("PUKEKO VET SUPPLIES", "PVS-04417", ("Tue, 01 Dec 2026", "2026-12-01"), "New Zealand dollars", [
    item("Surgical drape pack", "9", "packs", "132.00", "1,188.00"),
    item("Exam gloves, nitrile M", "9", "boxes", "46.80", "421.20"),
    item("Freight, North Island", None, None, None, "210.00"),
], "1,819.20", "2,092.08", ("exclusive", None, "272.88"), validity=("open for 30 days", "P30D"),
    payment="net 20 days"))

doc("oodb-17", "NZ", "builder's fixed-price quote with stages", ["lump sums", "staged payments as terms"], """
Ironsand Builders Ltd
FIXED PRICE QUOTE  IB-FP-0332
4 December 2026
Project: Deck and pergola, 7 Matai Street

Stage 1 – Deck framing and decking (lump sum)              5,400.00
Stage 2 – Pergola with polycarbonate roof (lump sum)       1,250.00
Balustrade glass panels                 3 x 180.00           540.00

Contract price excl. GST                                   7,190.00
GST                                                        1,078.50
Contract price incl. GST                                   8,268.50

This price is fixed until 31 January 2027.
Payment schedule: 10% deposit, then each stage invoiced on completion, due within 5 working days.
""", label("Ironsand Builders Ltd", "IB-FP-0332", ("4 December 2026", "2026-12-04"), None, [
    item("Stage 1 – Deck framing and decking (lump sum)", None, None, None, "5,400.00"),
    item("Stage 2 – Pergola with polycarbonate roof (lump sum)", None, None, None, "1,250.00"),
    item("Balustrade glass panels", "3", None, "180.00", "540.00"),
], "7,190.00", "8,268.50", ("exclusive", None, "1,078.50"), validity=("fixed until 31 January 2027", "2027-01-31"),
    payment="10% deposit, then each stage invoiced on completion, due within 5 working days."))

doc("oodb-18", "NZ", "café supplies text message, GST inclusive, no date", ["no date", "no quote number", "inclusive GST"], """
Hi Aroha, it's Ben from Flat White Roasters. Price for your weekly order:
25 x 1kg house blend beans @ $19.95 = $498.75
25 x 1L oat milk @ $7.40 = $185.00
Total $683.75 incl GST ($89.18 GST)
Usual account, pay by the 20th. Cheers!
""", label("Flat White Roasters", None, None, None, [
    item("1kg house blend beans", "25", None, "$19.95", "$498.75"),
    item("1L oat milk", "25", None, "$7.40", "$185.00"),
], None, "$683.75", ("inclusive", None, "$89.18"), payment="pay by the 20th"))

# ---------------------------------------------------------------- Malaysia

doc("oodb-19", "MY", "packaging supplier quote, ringgit, no tax line", ["bilingual heading", "terms as 'Tempoh bayaran'"], """
SYARIKAT KOTAK EMAS SDN BHD
SEBUT HARGA / QUOTATION   No: KE-SH-2026-778
Tarikh / Date: 01-12-2026

Bil  Keterangan / Description              Kuantiti   Harga (RM)   Jumlah (RM)
1    Corrugated carton 40x30x30cm            500 pcs       3.80       1,900.00
2    Custom logo printing, 1 colour          500 pcs       1.15         575.00
3    Printing plate (one-off)                  1 lot                     350.00

Jumlah / Total: RM 2,825.00

Tempoh bayaran / Payment term: 30 hari / days
Sah sehingga / Valid until: 31-12-2026
""", label("SYARIKAT KOTAK EMAS SDN BHD", "KE-SH-2026-778", ("01-12-2026", "2026-12-01"), "RM", [
    item("Corrugated carton 40x30x30cm", "500", "pcs", "3.80", "1,900.00"),
    item("Custom logo printing, 1 colour", "500", "pcs", "1.15", "575.00"),
    item("Printing plate (one-off)", "1", "lot", None, "350.00"),
], None, "2,825.00", validity=("31-12-2026", "2026-12-31"), payment="30 hari / days"))

doc("oodb-20", "MY", "medical equipment quote with a line discount", ["discount inside a row", "LC payment"], """
Medivance Healthcare (M) Sdn. Bhd.
QUOTATION MVH/Q/26/1204          Date: 3 Dec 2026
Customer: Klinik Seri Pagi

1. Patient monitor, 5-parameter        8 units x MYR 1,450.00              11,600.00
2. Spare SpO2 sensor                   8 units x MYR 120.00, less 5%          912.00

TOTAL (MYR)                                                              12,512.00

Delivery 3-4 weeks. Quotation valid for 60 days.
Payment: 50% with purchase order, 50% within 30 days of delivery.
""", label("Medivance Healthcare (M) Sdn. Bhd.", "MVH/Q/26/1204", ("3 Dec 2026", "2026-12-03"), "MYR", [
    item("Patient monitor, 5-parameter", "8", "units", "MYR 1,450.00", "11,600.00"),
    item("Spare SpO2 sensor", "8", "units", "MYR 120.00", "912.00", ("percent", "5%")),
], None, "12,512.00", validity=("valid for 60 days", "P60D"),
    payment="50% with purchase order, 50% within 30 days of delivery."))

doc("oodb-21", "MY", "event photography package with a fixed discount", ["fixed discount", "terms start with 'Deposit'"], """
Lensa Studio Photography (002345678-K)
Quotation No. LS-0921 · 30 Nov 2026

Photographer, full-day coverage ........ 30 hours  @ RM68.00   RM2,040.00
Photo albums, 30 pages ................. 2 sets    @ RM540.00  RM1,080.00

Sub-total            RM3,120.00
Year-end promo       -RM200.00
Total payable        RM2,920.00

Deposit RM500 to book the date; balance on the event day.
This quote is valid for 14 days.
""", label("Lensa Studio Photography", "LS-0921", ("30 Nov 2026", "2026-11-30"), "RM", [
    item("Photographer, full-day coverage", "30", "hours", "RM68.00", "RM2,040.00"),
    item("Photo albums, 30 pages", "2", "sets", "RM540.00", "RM1,080.00"),
], "RM3,120.00", "RM2,920.00", discounts=[ddisc("Year-end promo", "amount", None, "RM200.00")],
    validity=("valid for 14 days", "P14D"), payment="Deposit RM500 to book the date; balance on the event day."))

doc("oodb-22", "MY", "uniform tailor quote, plain list, no validity", ["no validity", "terms as cash on delivery wording"], """
Jahitan Kemas Enterprise
No. Sebut Harga: JK/112/26
4/12/2026

Baju korporat (corporate shirt), embroidered logo - 120 pcs - RM14.50 - RM1,740.00
Apron with pocket - 6 pcs - RM95.00 - RM570.00

Jumlah keseluruhan: RM2,310.00

Bayaran tunai semasa penghantaran (cash upon delivery).
""", label("Jahitan Kemas Enterprise", "JK/112/26", ("4/12/2026", "2026-12-04"), "RM", [
    item("Baju korporat (corporate shirt), embroidered logo", "120", "pcs", "RM14.50", "RM1,740.00"),
    item("Apron with pocket", "6", "pcs", "RM95.00", "RM570.00"),
], None, "RM2,310.00", payment="Bayaran tunai semasa penghantaran (cash upon delivery)."))

doc("oodb-23", "MY", "machinery service contract quote", ["lump sum plus quarterly visits", "terms 'net 45'"], """
TEKNO HIDRAULIK SDN BHD
Service Contract Proposal  TH-SCP-0451
Date: Wed, 02 Dec 2026     Currency: Ringgit

A. Annual overhaul of hydraulic press line (lump sum) ......... 8,800.00
B. Quarterly inspection visits: 4 visits x 650.00 ............. 2,600.00

Contract sum: 11,400.00

Proposal valid until 15/01/2027. Billing: net 45 days from invoice.
""", label("TEKNO HIDRAULIK SDN BHD", "TH-SCP-0451", ("Wed, 02 Dec 2026", "2026-12-02"), "Ringgit", [
    item("Annual overhaul of hydraulic press line (lump sum)", None, None, None, "8,800.00"),
    item("Quarterly inspection visits", "4", None, "650.00", "2,600.00"),
], None, "11,400.00", validity=("valid until 15/01/2027", "2027-01-15"),
    payment="net 45 days from invoice."))

doc("oodb-24", "MY", "food supplier quote by kilogram with terms beside validity", ["kg units", "validity and terms in one sentence"], """
Pasar Segar Wholesale Sdn Bhd
QUOTE PS-7719   01 Dec 2026

Chicken breast, boneless       45 kg    22.40    1,008.00
Mixed vegetables, cut          45 kg     6.10      274.50
Chilled delivery charge         1 lot              180.00

Total RM 1,462.50

Prices are valid for 7 days and payment is due 14 days after delivery.
""", label("Pasar Segar Wholesale Sdn Bhd", "PS-7719", ("01 Dec 2026", "2026-12-01"), "RM", [
    item("Chicken breast, boneless", "45", "kg", "22.40", "1,008.00"),
    item("Mixed vegetables, cut", "45", "kg", "6.10", "274.50"),
    item("Chilled delivery charge", "1", "lot", None, "180.00"),
], None, "1,462.50", validity=("valid for 7 days", "P7D"), payment="payment is due 14 days after delivery."))

# ---------------------------------------------------------------- United States

doc("oodb-25", "US", "SaaS hardware bundle quote, sales tax excluded", ["tax excluded note", "terms 'Due upon receipt'"], """
Clearpath POS, Inc.
Sales Quote CP-SQ-20461
Date: 12/01/2026      Expires: 12/31/2026

Item                              Qty    Unit Price      Total
POS terminal with stand            12      $349.00    $4,188.00
Receipt printer                    12       $49.00      $588.00

Subtotal: $4,776.00
Total (USD, before any applicable sales tax): $4,776.00

Terms: Due upon receipt.
""", label("Clearpath POS, Inc.", "CP-SQ-20461", ("12/01/2026", "2026-12-01"), "USD", [
    item("POS terminal with stand", "12", None, "$349.00", "$4,188.00"),
    item("Receipt printer", "12", None, "$49.00", "$588.00"),
], "$4,776.00", "$4,776.00", validity=("12/31/2026", "2026-12-31"), payment="Due upon receipt."))

doc("oodb-26", "US", "consulting proposal with a nonprofit discount", ["discount for nonprofits", "milestone billing terms"], """
Lakeshore Data Consulting LLC
PROPOSAL #LDC-2026-58
December 2, 2026

Prepared for: Riverside Food Bank

Services
  Data warehouse design sprint           3 weeks   $1,875.00/week    $5,625.00
  Dashboard build (hourly)              40 hours      $32.50/hour     $1,300.00

  Subtotal                                                           $6,925.00
  Nonprofit discount (5%)                                             ($346.25)
  Proposal total                                                     $6,578.75

This proposal is good through January 15, 2027.
Billing: 50% at kickoff, 50% on delivery, net 15.
""", label("Lakeshore Data Consulting LLC", "LDC-2026-58", ("December 2, 2026", "2026-12-02"), None, [
    item("Data warehouse design sprint", "3", "weeks", "$1,875.00", "$5,625.00"),
    item("Dashboard build (hourly)", "40", "hours", "$32.50", "$1,300.00"),
], "$6,925.00", "$6,578.75", discounts=[ddisc("Nonprofit discount (5%)", "percent", "5%", "$346.25")],
    validity=("good through January 15, 2027", "2027-01-15"), payment="50% at kickoff, 50% on delivery, net 15."))

doc("oodb-27", "US", "print shop quote with columns separated by pipes", ["pipe-separated rows", "no validity"], """
Bluebird Print & Ship | Quote BPS-3310 | Dec 1, 2026

Description | Qty | Price | Amount
Flyers, 8.5x11 gloss, 4/4 | 250 | 1.89 | 472.50
Envelopes, #10 printed | 250 | 0.62 | 155.00
Rush fee | 1 | 125.00 | 125.00

Total: $752.50

Payment required in full before printing.
""", label("Bluebird Print & Ship", "BPS-3310", ("Dec 1, 2026", "2026-12-01"), None, [
    item("Flyers, 8.5x11 gloss, 4/4", "250", None, "1.89", "472.50"),
    item("Envelopes, #10 printed", "250", None, "0.62", "155.00"),
    item("Rush fee", "1", None, "125.00", "125.00"),
], None, "$752.50", payment="Payment required in full before printing."))

doc("oodb-28", "US", "HVAC equipment quote with a per-unit instant rebate",
    ["fixed discount in a row", "terms 'Net 30, subject to credit approval'"], """
SUMMIT MECHANICAL SUPPLY CO.
Quotation SMS-Q-90314                         Date: Thu, 03 Dec 2026
Ship-to: Granite Ridge Apartments, Bldg C

Line  Item                                   Qty  Unit          Price      Adj.      Extended
1     Rooftop unit, 5-ton, gas/electric        6  ea         2,240.00   -150.00    13,290.00
2     Roof curb adapter                        6  ea           310.00               1,860.00

Total quote                                                             US$15,150.00

Quote valid 30 days. Freight included. Terms: Net 30, subject to credit approval.
""", label("SUMMIT MECHANICAL SUPPLY CO.", "SMS-Q-90314", ("Thu, 03 Dec 2026", "2026-12-03"), "US$", [
    item("Rooftop unit, 5-ton, gas/electric", "6", "ea", "2,240.00", "13,290.00", ("amount", "150.00")),
    item("Roof curb adapter", "6", "ea", "310.00", "1,860.00"),
], None, "15,150.00", validity=("valid 30 days", "P30D"), payment="Net 30, subject to credit approval."))

doc("oodb-29", "US", "wedding florist quote in prose", ["prices in sentences", "deposit terms"], """
Hi Jordan and Casey,

Thank you for meeting with us at Petal & Stem! Here is your estimate (#PS-1207), prepared November 30, 2026.

We'll create 18 centerpieces at $87.50 each ($1,575.00) and 2 arch installations at $415.00 each ($830.00), for a total of $2,405.00.

A 25% non-refundable retainer holds your date, with the remaining balance due two weeks before the wedding.
This estimate is valid for 30 days.

Warmly,
Petal & Stem Floral Design
""", label("Petal & Stem Floral Design", "PS-1207", ("November 30, 2026", "2026-11-30"), None, [
    item("centerpieces", "18", None, "$87.50", "$1,575.00"),
    item("arch installations", "2", None, "$415.00", "$830.00"),
], None, "$2,405.00", validity=("valid for 30 days", "P30D"),
    payment="A 25% non-refundable retainer holds your date, with the remaining balance due two weeks before the wedding."))

doc("oodb-30", "US", "construction bid with alternates excluded", ["bid form", "retainage in terms"], """
COPPERLINE ROOFING & SHEET METAL, INC.
BID PROPOSAL No. 26-0419
Date: December 4, 2026
Project: Maple Grove Library re-roof

Base bid – tear-off and new TPO membrane (lump sum)      $12,500.00
Insulation upgrade to R-30 (lump sum)                     $3,200.00
Sheet metal coping                     40 lf x $95.00     $3,800.00

TOTAL BASE BID                                           $19,500.00
(Alternate 1, gutter replacement, priced separately and not included.)

Bid valid for 45 days. Progress billing monthly; 5% retainage released at substantial completion.
""", label("COPPERLINE ROOFING & SHEET METAL, INC.", "26-0419", ("December 4, 2026", "2026-12-04"), None, [
    item("Base bid – tear-off and new TPO membrane (lump sum)", None, None, None, "$12,500.00"),
    item("Insulation upgrade to R-30 (lump sum)", None, None, None, "$3,200.00"),
    item("Sheet metal coping", "40", None, "$95.00", "$3,800.00"),
], None, "$19,500.00", validity=("valid for 45 days", "P45D"),
    payment="Progress billing monthly; 5% retainage released at substantial completion."))


def main() -> None:
    entries = []
    for id_, locale, layout, hard_cases, body, lab in DOCS:
        (HERE / f"{id_}.doc.txt").write_text(body, encoding="utf-8")
        (HERE / f"{id_}.label.json").write_text(json.dumps(lab, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        entries.append({"id": id_, "layout": layout, "hard_cases": hard_cases, "locale": locale,
                        "expected_check_failures": []})
    manifest = {"description": "Out-of-distribution set B: 30 more quotations written by hand on 2026-12-07, before "
                               "any retraining aimed at payment terms (docs/ood.md). All suppliers, people, "
                               "addresses and prices are fictional. Never used for training or prompt tuning.",
                "seeds": entries}
    (HERE / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(entries)} documents to {HERE}")


if __name__ == "__main__":
    main()
