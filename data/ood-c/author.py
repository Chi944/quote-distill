"""Write out-of-distribution set C: 30 more hand-written quotations and their labels (docs/ood.md).

    python data/ood-c/author.py        # writes oodc-NN.doc.txt, oodc-NN.label.json and manifest.json here
    python -m quote_distill.checks data/ood-c

Written on 2026-12-10, after the v4 tagger and the decoder edge rules were settled on sets A and B, and before any
work on line items or totals, so that the next change can be checked on quotations nobody has tuned against. Set C
leans on what the students still get wrong: many line items, sections and notes between rows, rows split over two
lines, quantities after prices, free and zero rows, and totals under names the generator never prints ("Net payable",
"Balance", "Amount due"). Same rules as sets A and B (data/ood/author.py, whose label helpers this script reuses).
Everything is fictional. Never used for training or prompt tuning.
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

doc("oodc-01", "SG", "office fit-out with section headings and section subtotals",
    ["items grouped under headings", "section subtotals before the overall subtotal"], """
LINDENWOOD INTERIORS PTE LTD
Quotation LWI-2612-031          10 Dec 2026
Project: Level 7 pantry and meeting room

A. CARPENTRY
   Pantry base cabinets                    4.2 m      @ 520.00      2,184.00
   Overhead cabinets                       3.6 m      @ 410.00      1,476.00
   Section A                                                        3,660.00

B. ELECTRICAL
   Power points (twin)                     6 nos      @ 85.00         510.00
   LED downlights                         12 pcs      @ 48.00         576.00
   Section B                                                        1,086.00

Subtotal (A+B)                                                      4,746.00
GST 9%                                                                427.14
Total (SGD)                                                         5,173.14

Validity: 30 days. Payment: 50% upon confirmation, 50% upon handover.
""", label("LINDENWOOD INTERIORS PTE LTD", "LWI-2612-031", ("10 Dec 2026", "2026-12-10"), "SGD", [
    item("Pantry base cabinets", "4.2", "m", "520.00", "2,184.00"),
    item("Overhead cabinets", "3.6", "m", "410.00", "1,476.00"),
    item("Power points (twin)", "6", "nos", "85.00", "510.00"),
    item("LED downlights", "12", "pcs", "48.00", "576.00"),
], "4,746.00", "5,173.14", ("exclusive", "9%", "427.14"), validity=("30 days", "P30D"),
    payment="50% upon confirmation, 50% upon handover."))

doc("oodc-02", "SG", "lab consumables, ten rows with catalogue numbers", ["ten line items", "catalogue number column"], """
Veridian Scientific Supplies Pte Ltd
Quotation No: VSS/Q/26/5518        Date: 09/12/2026
Currency: SGD

No  Cat. No.    Description                         Qty   UOM    Unit Price      Amount
1   VS-1001     Nitrile gloves, size M                20   box         7.80      156.00
2   VS-1002     Nitrile gloves, size L                20   box         7.80      156.00
3   VS-2210     Pipette tips 200ul, racked            15   pack       18.50      277.50
4   VS-2211     Pipette tips 1000ul, racked           15   pack       21.00      315.00
5   VS-3040     Centrifuge tubes 50ml                 10   pack       24.90      249.00
6   VS-3041     Centrifuge tubes 15ml                 10   pack       19.90      199.00
7   VS-4100     Lab marker, fine tip                  30   pcs         2.10       63.00
8   VS-5002     Parafilm roll 4in x 125ft              4   roll       46.00      184.00
9   VS-6120     Bench protector sheets                 6   pack       32.50      195.00
10  VS-7005     Sharps container 5L                    8   pcs        11.40       91.20

                                                       Total before GST      1,885.70
                                                       GST @ 9%                169.71
                                                       Total Amount          2,055.41

Delivery within 5 working days. Terms: 30 days from invoice.
""", label("Veridian Scientific Supplies Pte Ltd", "VSS/Q/26/5518", ("09/12/2026", "2026-12-09"), "SGD", [
    item("Nitrile gloves, size M", "20", "box", "7.80", "156.00"),
    item("Nitrile gloves, size L", "20", "box", "7.80", "156.00"),
    item("Pipette tips 200ul, racked", "15", "pack", "18.50", "277.50"),
    item("Pipette tips 1000ul, racked", "15", "pack", "21.00", "315.00"),
    item("Centrifuge tubes 50ml", "10", "pack", "24.90", "249.00"),
    item("Centrifuge tubes 15ml", "10", "pack", "19.90", "199.00"),
    item("Lab marker, fine tip", "30", "pcs", "2.10", "63.00"),
    item("Parafilm roll 4in x 125ft", "4", "roll", "46.00", "184.00"),
    item("Bench protector sheets", "6", "pack", "32.50", "195.00"),
    item("Sharps container 5L", "8", "pcs", "11.40", "91.20"),
], "1,885.70", "2,055.41", ("exclusive", "9%", "169.71"), payment="30 days from invoice."))

doc("oodc-03", "SG", "aircon servicing contract with a free row", ["a row priced as FOC", "amount due named 'Net payable'"], """
COOLBREEZE M&E SERVICES
Service Contract Quotation  CB-SC-0412
Date: 8 Dec 2026

Quarterly servicing, ceiling cassette units      16 units  x  S$55.00   =   S$880.00
Gas top-up (as required)                          16 units  x  S$30.00   =   S$480.00
Annual condition report                            1 set                      S$0.00 (FOC)

Contract sum            S$1,360.00
GST 9%                    S$122.40
Net payable             S$1,482.40

Quotation valid till 31 Dec 2026.
""", label("COOLBREEZE M&E SERVICES", "CB-SC-0412", ("8 Dec 2026", "2026-12-08"), "S$", [
    item("Quarterly servicing, ceiling cassette units", "16", "units", "S$55.00", "S$880.00"),
    item("Gas top-up (as required)", "16", "units", "S$30.00", "S$480.00"),
    item("Annual condition report", "1", "set", None, "S$0.00"),
], "S$1,360.00", "S$1,482.40", ("exclusive", "9%", "S$122.40"), validity=("valid till 31 Dec 2026", "2026-12-31")))

doc("oodc-04", "SG", "price first, then quantity, one item per line", ["unit price before quantity", "no line totals printed"], """
From: Sales, Oriole Packaging
Date: 9 December 2026
Subject: Quote OP-77120 for bubble wrap and tape

Hi Jasmine, prices as follows (SGD, before GST):

- Bubble wrap roll 1m x 100m: $38.00 per roll, you need 12 rolls
- OPP tape 48mm clear: $1.20 per roll, 144 rolls
- Kraft paper 900mm: $64.00 per roll, 3 rolls

Subtotal $820.80, GST $73.87, total $894.67.
Payment cash on delivery. Price holds 14 days.
""", label("Oriole Packaging", "OP-77120", ("9 December 2026", "2026-12-09"), "SGD", [
    item("Bubble wrap roll 1m x 100m", "12", "rolls", "$38.00", None),
    item("OPP tape 48mm clear", "144", "rolls", "$1.20", None),
    item("Kraft paper 900mm", "3", "rolls", "$64.00", None),
], "$820.80", "$894.67", ("exclusive", None, "$73.87"), validity=("holds 14 days", "P14D"),
    payment="cash on delivery."))

doc("oodc-05", "SG", "two-line rows: description above, figures below", ["each row on two lines", "inclusive GST"], """
GREENLEAF LANDSCAPE CO.
QUOTE GLC/0931   (10/12/2026)

Supply of potted ficus, 1.5m
      6 pcs    $185.00    $1,110.00
Self-watering planter boxes, fibreglass
      6 pcs    $142.00      $852.00
Monthly plant care visit
      12 months   $90.00   $1,080.00

TOTAL $3,042.00
All prices include 9% GST ($251.17).
""", label("GREENLEAF LANDSCAPE CO.", "GLC/0931", ("10/12/2026", "2026-12-10"), None, [
    item("Supply of potted ficus, 1.5m", "6", "pcs", "$185.00", "$1,110.00"),
    item("Self-watering planter boxes, fibreglass", "6", "pcs", "$142.00", "$852.00"),
    item("Monthly plant care visit", "12", "months", "$90.00", "$1,080.00"),
], None, "$3,042.00", ("inclusive", "9%", "$251.17")))

doc("oodc-06", "SG", "training course quote with a per-head line and a document discount",
    ["group discount after subtotal", "total called 'Amount due'"], """
Brightpath Learning Academy
Quotation BLA-2026-1209
Date: 9 Dec 2026  |  Client: Tembusu Facilities

Course: Workplace First Aid (2 days)
  Participants ............................ 18 pax ............ S$290.00 each ....... S$5,220.00
  Course materials and certificates ....... 18 sets ........... S$25.00 each ........ S$450.00

Subtotal                                                       S$5,670.00
Group booking discount (8%)                                     S$453.60
After discount                                                 S$5,216.40
GST 9%                                                           S$469.48
Amount due                                                     S$5,685.88
""", label("Brightpath Learning Academy", "BLA-2026-1209", ("9 Dec 2026", "2026-12-09"), "S$", [
    item("Participants", "18", None, "S$290.00", "S$5,220.00"),
    item("Course materials and certificates", "18", "sets", "S$25.00", "S$450.00"),
], "S$5,670.00", "S$5,685.88", ("exclusive", "9%", "S$469.48"),
    discounts=[ddisc("Group booking discount (8%)", "percent", "8%", "S$453.60")]))

# ---------------------------------------------------------------- Australia

doc("oodc-07", "AU", "electrician's quote, labour and materials sections",
    ["labour and materials as sections", "GST line without a rate"], """
Brightspark Electrical Pty Ltd
ABN 61 448 902 117
QUOTE #4471                                  Date 8/12/2026

LABOUR
  Electrician               14 hrs @ $98.00          $1,372.00
  Apprentice                14 hrs @ $55.00            $770.00

MATERIALS
  Switchboard upgrade kit    1 ea @ $1,240.00        $1,240.00
  RCBO safety switches       8 ea @ $68.50             $548.00
  Cable 2.5mm TPS            2 rolls @ $189.00         $378.00

                                      Subtotal       $4,308.00
                                      GST              $430.80
                                      TOTAL          $4,738.80

Valid 30 days. 7 day payment terms from invoice.
""", label("Brightspark Electrical Pty Ltd", "4471", ("8/12/2026", "2026-12-08"), None, [
    item("Electrician", "14", "hrs", "$98.00", "$1,372.00"),
    item("Apprentice", "14", "hrs", "$55.00", "$770.00"),
    item("Switchboard upgrade kit", "1", "ea", "$1,240.00", "$1,240.00"),
    item("RCBO safety switches", "8", "ea", "$68.50", "$548.00"),
    item("Cable 2.5mm TPS", "2", "rolls", "$189.00", "$378.00"),
], "$4,308.00", "$4,738.80", ("exclusive", None, "$430.80"), validity=("Valid 30 days", "P30D"),
    payment="7 day payment terms from invoice."))

doc("oodc-08", "AU", "café wholesale order with notes under rows", ["a note line under some rows", "total called 'Balance'"], """
Harbour Bean Co. — wholesale quote HBC-2241
9 Dec 2026, prices AUD ex GST

Espresso blend 1kg            x 30     $36.00     $1,080.00
   (roasted to order, ships Mondays)
Decaf blend 1kg               x 6      $41.00       $246.00
Chai syrup 1L                 x 12     $14.50       $174.00
   (minimum order 6)
Paper cups 8oz (sleeve of 50) x 40     $6.20        $248.00

Net                                      $1,748.00
GST 10%                                    $174.80
Balance                                  $1,922.80

Account terms: 14 days end of month.
""", label("Harbour Bean Co.", "HBC-2241", ("9 Dec 2026", "2026-12-09"), "AUD", [
    item("Espresso blend 1kg", "30", None, "$36.00", "$1,080.00"),
    item("Decaf blend 1kg", "6", None, "$41.00", "$246.00"),
    item("Chai syrup 1L", "12", None, "$14.50", "$174.00"),
    item("Paper cups 8oz (sleeve of 50)", "40", None, "$6.20", "$248.00"),
], "$1,748.00", "$1,922.80", ("exclusive", "10%", "$174.80"), payment="14 days end of month."))

doc("oodc-09", "AU", "plumber's quote with an excluded optional item",
    ["an optional item priced but not in the total", "GST-inclusive total"], """
Rapid Flow Plumbing
Quote No. RFP-1187   Date: 10/12/2026

Replace hot water system (250L electric), supplied and installed    $2,450.00
Tempering valve                                                      $185.00
Remove and dispose of old unit                                       $120.00

Quote total (GST incl.)                                            $2,755.00
GST included                                                         $250.45

OPTIONAL (not included above): water filter under sink $390.00

This price is good for 21 days. Payment on completion.
""", label("Rapid Flow Plumbing", "RFP-1187", ("10/12/2026", "2026-12-10"), None, [
    item("Replace hot water system (250L electric), supplied and installed", None, None, None, "$2,450.00"),
    item("Tempering valve", None, None, None, "$185.00"),
    item("Remove and dispose of old unit", None, None, None, "$120.00"),
], None, "$2,755.00", ("inclusive", None, "$250.45"), validity=("good for 21 days", "P21D"),
    payment="Payment on completion."))

doc("oodc-10", "AU", "school uniforms, size breakdown rows", ["same item in several sizes", "many rows"], """
Wattle Schoolwear
QUOTATION  WS-Q-3390
Date: 07/12/2026
For: Banksia Primary School P&C

Polo shirt, size 6        25   $22.00    $550.00
Polo shirt, size 8        40   $22.00    $880.00
Polo shirt, size 10       35   $24.00    $840.00
Polo shirt, size 12       20   $24.00    $480.00
Bucket hat, S/M           60   $14.00    $840.00
Bucket hat, L/XL          40   $14.00    $560.00
Embroidery set-up fee      1   $95.00     $95.00

Subtotal                            $4,245.00
School discount 10%                   $424.50
GST                                   $382.05
Total                               $4,202.55

Prices valid until 28/02/2027. Payment 30 days.
""", label("Wattle Schoolwear", "WS-Q-3390", ("07/12/2026", "2026-12-07"), None, [
    item("Polo shirt, size 6", "25", None, "$22.00", "$550.00"),
    item("Polo shirt, size 8", "40", None, "$22.00", "$880.00"),
    item("Polo shirt, size 10", "35", None, "$24.00", "$840.00"),
    item("Polo shirt, size 12", "20", None, "$24.00", "$480.00"),
    item("Bucket hat, S/M", "60", None, "$14.00", "$840.00"),
    item("Bucket hat, L/XL", "40", None, "$14.00", "$560.00"),
    item("Embroidery set-up fee", "1", None, "$95.00", "$95.00"),
], "$4,245.00", "$4,202.55", ("exclusive", None, "$382.05"),
    discounts=[ddisc("School discount 10%", "percent", "10%", "$424.50")],
    validity=("valid until 28/02/2027", "2027-02-28"), payment="Payment 30 days."))

doc("oodc-11", "AU", "totals block printed above the items", ["summary before the item list", "no subtotal word"], """
COASTLINE SIGNS & GRAPHICS
Quote CSG-6610 · 9 December 2026

QUOTE SUMMARY
  Amount (ex GST)   $3,180.00
  GST 10%             $318.00
  Amount payable    $3,498.00

DETAIL
  Illuminated shopfront lightbox 3m x 0.9m      1 ea    $2,650.00
  Vinyl window graphics                         6 m²       $65.00    $390.00
  Installation (2 installers, half day)         1 lot     $140.00

Valid 14 days. 50% deposit, balance before installation.
""", label("COASTLINE SIGNS & GRAPHICS", "CSG-6610", ("9 December 2026", "2026-12-09"), None, [
    item("Illuminated shopfront lightbox 3m x 0.9m", "1", "ea", None, "$2,650.00"),
    item("Vinyl window graphics", "6", "m²", "$65.00", "$390.00"),
    item("Installation (2 installers, half day)", "1", "lot", None, "$140.00"),
], "$3,180.00", "$3,498.00", ("exclusive", "10%", "$318.00"), validity=("Valid 14 days", "P14D"),
    payment="50% deposit, balance before installation."))

doc("oodc-12", "AU", "freight quote, per-pallet rows and a fuel levy", ["levy as a line item", "kg weights in descriptions"], """
Southern Haul Logistics
Freight Quote SHL-55031          Date: 10 Dec 2026
Route: Melbourne to Adelaide

Pallet (up to 500 kg)                 8 pallets   @ $142.00     $1,136.00
Tail-lift delivery                    1 lot                       $85.00
Fuel levy (12.5% of freight)                                     $142.00

Freight charges                                                $1,363.00
GST 10%                                                          $136.30
Total including GST                                            $1,499.30

Quote valid for 7 days. Payment strictly 7 days.
""", label("Southern Haul Logistics", "SHL-55031", ("10 Dec 2026", "2026-12-10"), None, [
    item("Pallet (up to 500 kg)", "8", None, "$142.00", "$1,136.00"),
    item("Tail-lift delivery", "1", "lot", None, "$85.00"),
    item("Fuel levy (12.5% of freight)", None, None, None, "$142.00"),
], "$1,363.00", "$1,499.30", ("exclusive", "10%", "$136.30"), validity=("valid for 7 days", "P7D"),
    payment="Payment strictly 7 days."))

# ---------------------------------------------------------------- New Zealand

doc("oodc-13", "NZ", "builder's quote with provisional sums", ["provisional sum rows", "GST 15% added"], """
Kahikatea Builders Ltd
Quote KB-26-208          Date: 8 December 2026
Job: Bathroom renovation, 14 Rata Street

Demolition and strip-out                              1 lot      $1,850.00
Waterproofing and tiling                             18 m2  @ $165.00   $2,970.00
Vanity and fittings (provisional sum)                             $1,200.00
Plumbing (provisional sum)                                        $2,400.00

Subtotal                                                          $8,420.00
GST 15%                                                           $1,263.00
Quote total                                                       $9,683.00

Quote valid 60 days. Progress payments fortnightly.
""", label("Kahikatea Builders Ltd", "KB-26-208", ("8 December 2026", "2026-12-08"), None, [
    item("Demolition and strip-out", "1", "lot", None, "$1,850.00"),
    item("Waterproofing and tiling", "18", "m2", "$165.00", "$2,970.00"),
    item("Vanity and fittings (provisional sum)", None, None, None, "$1,200.00"),
    item("Plumbing (provisional sum)", None, None, None, "$2,400.00"),
], "$8,420.00", "$9,683.00", ("exclusive", "15%", "$1,263.00"), validity=("valid 60 days", "P60D"),
    payment="Progress payments fortnightly."))

doc("oodc-14", "NZ", "orchard supplies, quantity in words and figures", ["quantities written as words", "GST inclusive"], """
Te Puke Orchard Supplies
Quotation TPOS-4418, 9/12/2026
Prices in NZD, GST inclusive

twelve (12) rolls bird netting 4m x 100m at $289.00 = $3,468.00
six (6) packs kiwifruit clips at $34.50 = $207.00
two (2) sets pruning saws at $79.00 = $158.00

Total: $3,833.00 (GST $499.96 included)
Payment by the 20th of the month following.
""", label("Te Puke Orchard Supplies", "TPOS-4418", ("9/12/2026", "2026-12-09"), "NZD", [
    item("bird netting 4m x 100m", "12", "rolls", "$289.00", "$3,468.00"),
    item("kiwifruit clips", "6", "packs", "$34.50", "$207.00"),
    item("pruning saws", "2", "sets", "$79.00", "$158.00"),
], None, "$3,833.00", ("inclusive", None, "$499.96"), payment="by the 20th of the month following."))

doc("oodc-15", "NZ", "IT managed services, monthly and once-off sections",
    ["monthly and once-off charges in one total", "per-user rows"], """
Kauri Cloud Services
QUOTE  KCS-Q-0871
Issued 10 Dec 2026

Monthly (first month shown)
  Managed desktop support        22 users   $38.00     $836.00
  Microsoft 365 Business         22 users   $32.40     $712.80
  Backup storage 500GB            1 month   $95.00      $95.00
Once-off
  Onboarding and migration        1 lot               $1,450.00

Total excl. GST          $3,093.80
GST 15%                    $464.07
Total incl. GST          $3,557.87

This quote expires 31/01/2027. Monthly fees invoiced in advance, due on the 20th.
""", label("Kauri Cloud Services", "KCS-Q-0871", ("10 Dec 2026", "2026-12-10"), None, [
    item("Managed desktop support", "22", None, "$38.00", "$836.00"),
    item("Microsoft 365 Business", "22", None, "$32.40", "$712.80"),
    item("Backup storage 500GB", "1", "month", "$95.00", "$95.00"),
    item("Onboarding and migration", "1", "lot", None, "$1,450.00"),
], "$3,093.80", "$3,557.87", ("exclusive", "15%", "$464.07"), validity=("expires 31/01/2027", "2027-01-31"),
    payment="Monthly fees invoiced in advance, due on the 20th."))

doc("oodc-16", "NZ", "tyre shop quote, wheel alignment as a zero row", ["a zero-priced row", "total called 'To pay'"], """
TREADWELL TYRES — NEW PLYMOUTH
Quote TT-90342   9 Dec 2026
Vehicle: Toyota Hilux, rego ABC123

4  x  265/65R17 all-terrain tyre      $329.00 ea     $1,316.00
4  x  fitting and balancing            $25.00 ea       $100.00
1  x  wheel alignment                   promo            $0.00
4  x  valve replacement                 $6.50 ea        $26.00

To pay (incl GST)                                     $1,442.00
GST component                                           $188.09
""", label("TREADWELL TYRES — NEW PLYMOUTH", "TT-90342", ("9 Dec 2026", "2026-12-09"), None, [
    item("265/65R17 all-terrain tyre", "4", None, "$329.00", "$1,316.00"),
    item("fitting and balancing", "4", None, "$25.00", "$100.00"),
    item("wheel alignment", "1", None, None, "$0.00"),
    item("valve replacement", "4", None, "$6.50", "$26.00"),
], None, "$1,442.00", ("inclusive", None, "$188.09")))

doc("oodc-17", "NZ", "catering quote in a sentence-per-item email", ["items in sentences", "subtotal and total in one sentence"], """
Hi Aroha,

Thanks for thinking of Kōwhai Kitchen for your end-of-year function. For 45 guests we'd do the grazing table at $32.00
a head ($1,440.00), dessert cups at $7.50 each for 45 ($337.50), and two wait staff for 4 hours each, that's 8 hours at
$42.00 ($336.00).

That comes to $2,113.50 plus GST of $317.03, so $2,430.53 all up. Quote no. KK-1271, dated 10/12/2026.
We'd need a 25% deposit to lock in the date. Happy to hold this price for 14 days.

Ngā mihi,
Kōwhai Kitchen
""", label("Kōwhai Kitchen", "KK-1271", ("10/12/2026", "2026-12-10"), None, [
    item("grazing table", "45", None, "$32.00", "$1,440.00"),
    item("dessert cups", "45", None, "$7.50", "$337.50"),
    item("two wait staff for 4 hours each", "8", "hours", "$42.00", "$336.00"),
], "$2,113.50", "$2,430.53", ("exclusive", None, "$317.03"), validity=("hold this price for 14 days", "P14D"),
    payment="25% deposit to lock in the date."))

doc("oodc-18", "NZ", "fencing supplier with a trade discount per row", ["discount column with amounts", "GST rate in the heading"], """
Southern Alps Fencing Supplies
TRADE QUOTE  SAF-31207                 Date 08/12/2026
All prices exclude GST (15%)

Item                          Qty    Price      Less       Net
Treated posts 1.8m 100mm      120    $9.80     $58.80    $1,117.20
Wire, high tensile 2.5mm        6    $128.00   $38.40      $729.60
Staples 40mm 5kg                4    $32.00        -       $128.00

Sub Total                                               $1,974.80
GST                                                       $296.22
TOTAL                                                   $2,271.02

Collect from yard or delivery at cost. Trade account: 20th of the month.
""", label("Southern Alps Fencing Supplies", "SAF-31207", ("08/12/2026", "2026-12-08"), None, [
    item("Treated posts 1.8m 100mm", "120", None, "$9.80", "$1,117.20", ("amount", "$58.80")),
    item("Wire, high tensile 2.5mm", "6", None, "$128.00", "$729.60", ("amount", "$38.40")),
    item("Staples 40mm 5kg", "4", None, "$32.00", "$128.00"),
], "$1,974.80", "$2,271.02", ("exclusive", "15%", "$296.22"), payment="Trade account: 20th of the month."))

# ---------------------------------------------------------------- Malaysia

doc("oodc-19", "MY", "hardware store quote, Malay and English columns", ["bilingual column headings", "no tax line"], """
KEDAI PERKAKASAN SINAR JAYA
SEBUTHARGA No. SJ/12/0588     Tarikh: 09/12/2026

Barang / Item                        Kuantiti   Harga Seunit   Jumlah
Simen Portland 50kg                  40 bags        RM19.50    RM780.00
Pasir halus (fine sand)               3 tonnes      RM65.00    RM195.00
Batu bata merah                    2000 pcs          RM0.42    RM840.00
Besi bar 10mm x 12m                  25 lengths     RM28.80    RM720.00

JUMLAH BESAR / GRAND TOTAL                                    RM2,535.00

Harga sah 7 hari. Bayaran tunai semasa penghantaran.
""", label("KEDAI PERKAKASAN SINAR JAYA", "SJ/12/0588", ("09/12/2026", "2026-12-09"), "RM", [
    item("Simen Portland 50kg", "40", "bags", "RM19.50", "RM780.00"),
    item("Pasir halus (fine sand)", "3", "tonnes", "RM65.00", "RM195.00"),
    item("Batu bata merah", "2000", "pcs", "RM0.42", "RM840.00"),
    item("Besi bar 10mm x 12m", "25", "lengths", "RM28.80", "RM720.00"),
], None, "RM2,535.00", payment="Bayaran tunai semasa penghantaran."))

doc("oodc-20", "MY", "corporate gifts with a free-of-charge sample row", ["sample row at zero", "discount as a fixed amount"], """
Teratai Gifts & Premiums Sdn Bhd
Quotation TGP-Q-26-1415                  10 Dec 2026
Customer: Seri Mutiara Holdings

1. Leather notebook A5, debossed logo        200 pcs   x  RM24.00   =  RM4,800.00
2. Insulated tumbler 500ml, laser engraved   200 pcs   x  RM18.50   =  RM3,700.00
3. Gift box with sleeve                      200 pcs   x   RM6.80   =  RM1,360.00
4. Pre-production sample set                   1 set                       RM0.00

Total                                                                 RM9,860.00
Less: early-confirmation discount                                       RM360.00
Nett total                                                            RM9,500.00

Validity 30 days. 50% deposit on PO, balance before delivery.
""", label("Teratai Gifts & Premiums Sdn Bhd", "TGP-Q-26-1415", ("10 Dec 2026", "2026-12-10"), "RM", [
    item("Leather notebook A5, debossed logo", "200", "pcs", "RM24.00", "RM4,800.00"),
    item("Insulated tumbler 500ml, laser engraved", "200", "pcs", "RM18.50", "RM3,700.00"),
    item("Gift box with sleeve", "200", "pcs", "RM6.80", "RM1,360.00"),
    item("Pre-production sample set", "1", "set", None, "RM0.00"),
], "RM9,860.00", "RM9,500.00",
    discounts=[ddisc("early-confirmation discount", "amount", None, "RM360.00")],
    validity=("Validity 30 days", "P30D"), payment="50% deposit on PO, balance before delivery."))

doc("oodc-21", "MY", "solar installation, system and add-on sections", ["kWp quantities", "total named 'Total Investment'"], """
SURIA HIJAU ENERGY SDN. BHD.
PROPOSAL & QUOTATION  SHE/PQ/2026/339
Date: 08-12-2026

SYSTEM (8.4 kWp)
  Solar PV panels 420W               20 pcs    RM610.00    RM12,200.00
  Hybrid inverter 8kW                 1 pc     RM6,900.00   RM6,900.00
  Mounting and cabling                1 lot                 RM3,400.00
ADD-ON
  Battery 10kWh                       1 pc    RM14,500.00  RM14,500.00

Total Investment                                           RM37,000.00

Offer valid until 15-01-2027. Payment: 30% deposit, 60% on delivery, 10% on commissioning.
""", label("SURIA HIJAU ENERGY SDN. BHD.", "SHE/PQ/2026/339", ("08-12-2026", "2026-12-08"), "RM", [
    item("Solar PV panels 420W", "20", "pcs", "RM610.00", "RM12,200.00"),
    item("Hybrid inverter 8kW", "1", "pc", "RM6,900.00", "RM6,900.00"),
    item("Mounting and cabling", "1", "lot", None, "RM3,400.00"),
    item("Battery 10kWh", "1", "pc", "RM14,500.00", "RM14,500.00"),
], None, "RM37,000.00", validity=("valid until 15-01-2027", "2027-01-15"),
    payment="30% deposit, 60% on delivery, 10% on commissioning."))

doc("oodc-22", "MY", "printing quote with quantity tiers, one chosen", ["tier table where one row is the quote", "MYR suffix"], """
Cetak Pantas Enterprise
Quote CPE 2026/877   9 Dis 2026 / 9 Dec 2026

Flyers A5, 2 sides, 128gsm art paper
  Quantity 5,000   :   0.098 each   =   490.00 MYR   <- quoted
Lamination, matt (one side)
  Quantity 5,000   :   0.030 each   =   150.00 MYR
Delivery within Klang Valley                         35.00 MYR

Total payable   675.00 MYR

Proof approval required before printing. Payment: full payment before printing.
""", label("Cetak Pantas Enterprise", "CPE 2026/877", ("9 Dec 2026", "2026-12-09"), "MYR", [
    item("Flyers A5, 2 sides, 128gsm art paper", "5,000", None, "0.098", "490.00"),
    item("Lamination, matt (one side)", "5,000", None, "0.030", "150.00"),
    item("Delivery within Klang Valley", None, None, None, "35.00"),
], None, "675.00", payment="full payment before printing."))

doc("oodc-23", "MY", "cleaning contract, monthly rows for three sites", ["one service at three sites", "months as the unit"], """
KILAUAN BERSIH SERVICES
Quotation No.: KBS-Q-1208-02
Date: 10/12/2026

Office cleaning, 5 days a week
  Site 1  Menara Alpha, Level 12           12 months   RM2,150.00   RM25,800.00
  Site 2  Menara Alpha, Level 14           12 months   RM1,980.00   RM23,760.00
  Site 3  Warehouse, Shah Alam             12 months   RM2,600.00   RM31,200.00

Contract value (12 months)                                         RM80,760.00

Monthly billing, payment within 30 days of invoice. Rates fixed for the contract period.
""", label("KILAUAN BERSIH SERVICES", "KBS-Q-1208-02", ("10/12/2026", "2026-12-10"), "RM", [
    item("Site 1  Menara Alpha, Level 12", "12", "months", "RM2,150.00", "RM25,800.00"),
    item("Site 2  Menara Alpha, Level 14", "12", "months", "RM1,980.00", "RM23,760.00"),
    item("Site 3  Warehouse, Shah Alam", "12", "months", "RM2,600.00", "RM31,200.00"),
], None, "RM80,760.00", payment="Monthly billing, payment within 30 days of invoice."))

doc("oodc-24", "MY", "furniture quote with a percentage discount and a delivery charge after it",
    ["delivery listed as a line item", "discount on the whole order"], """
Rumah Jati Furniture
QUOTE RJF-6603          Date 09/12/2026

Teak dining table 8-seater          1 set     RM5,800.00
Teak dining chair                   8 pcs     RM640.00     RM5,120.00
Sideboard 1.8m                      1 pc      RM3,200.00

Delivery and assembly               1 lot     RM350.00

Sub-total                                     RM14,470.00
Discount 5%                                      RM723.50
Grand Total                                   RM13,746.50

Quotation valid 14 days. Balance payable before delivery.
""", label("Rumah Jati Furniture", "RJF-6603", ("09/12/2026", "2026-12-09"), None, [
    item("Teak dining table 8-seater", "1", "set", None, "RM5,800.00"),
    item("Teak dining chair", "8", "pcs", "RM640.00", "RM5,120.00"),
    item("Sideboard 1.8m", "1", "pc", None, "RM3,200.00"),
    item("Delivery and assembly", "1", "lot", None, "RM350.00"),
], "RM14,470.00", "RM13,746.50", discounts=[ddisc("Discount 5%", "percent", "5%", "RM723.50")],
    validity=("valid 14 days", "P14D"), payment="Balance payable before delivery."))

# ---------------------------------------------------------------- United States

doc("oodc-25", "US", "landscaping estimate with phases", ["phases as sections", "no tax line"], """
OAK HOLLOW LANDSCAPE DESIGN, LLC
ESTIMATE #OH-2318
December 9, 2026

Phase 1 – Site prep
  Sod removal                          1,200 sq ft x $0.85        $1,020.00
  Grading                                 1 lump sum              $1,400.00
Phase 2 – Planting
  Shrubs, 3 gallon                          24 x $38.00             $912.00
  Shade trees, 15 gallon                     4 x $265.00          $1,060.00
Phase 3 – Irrigation
  Drip irrigation zone                       3 x $720.00          $2,160.00

ESTIMATE TOTAL                                                    $6,552.00

Estimate good for 30 days. 1/3 deposit to schedule; balance due at completion.
""", label("OAK HOLLOW LANDSCAPE DESIGN, LLC", "OH-2318", ("December 9, 2026", "2026-12-09"), None, [
    item("Sod removal", "1,200", None, "$0.85", "$1,020.00"),
    item("Grading", "1", "lump sum", None, "$1,400.00"),
    item("Shrubs, 3 gallon", "24", None, "$38.00", "$912.00"),
    item("Shade trees, 15 gallon", "4", None, "$265.00", "$1,060.00"),
    item("Drip irrigation zone", "3", None, "$720.00", "$2,160.00"),
], None, "$6,552.00", validity=("good for 30 days", "P30D"),
    payment="1/3 deposit to schedule; balance due at completion."))

doc("oodc-26", "US", "software licence renewal with a multi-year discount", ["per-seat annual rows", "discount line then total"], """
Northbeam Analytics, Inc.
Renewal Quote NB-R-50812
Quote date: 12/08/2026
Bill to: Calder & Finch LLP

Product                               Seats   Annual/seat     Extended
Northbeam Pro                            35       $420.00     $14,700.00
Northbeam Viewer                         60        $60.00      $3,600.00
Premium support                           1     $2,500.00      $2,500.00

List total                                                  $20,800.00
Two-year commitment discount (12%)                           $2,496.00
Total due                                                   $18,304.00

Quote expires 12/31/2026. Net 30.
""", label("Northbeam Analytics, Inc.", "NB-R-50812", ("12/08/2026", "2026-12-08"), None, [
    item("Northbeam Pro", "35", None, "$420.00", "$14,700.00"),
    item("Northbeam Viewer", "60", None, "$60.00", "$3,600.00"),
    item("Premium support", "1", None, "$2,500.00", "$2,500.00"),
], "$20,800.00", "$18,304.00", discounts=[ddisc("Two-year commitment discount (12%)", "percent", "12%", "$2,496.00")],
    validity=("expires 12/31/2026", "2026-12-31"), payment="Net 30."))

doc("oodc-27", "US", "auto body shop estimate, parts and labor columns",
    ["parts and labor in separate columns per row", "totals for each column"], """
Riverside Collision Center
ESTIMATE  RCC-77415          Date: 12/09/2026
Vehicle: 2021 Honda CR-V

Operation                          Parts        Labor        Line
Front bumper cover, replace       $412.00      $168.00      $580.00
Headlamp assembly, left           $389.00       $84.00      $473.00
Paint and blend                   $145.00      $336.00      $481.00

Parts total                       $946.00
Labor total                                   $588.00
Estimate total                  $1,534.00

Estimate valid for 30 days. Payment due at vehicle pickup.
""", label("Riverside Collision Center", "RCC-77415", ("12/09/2026", "2026-12-09"), None, [
    item("Front bumper cover, replace", None, None, None, "$580.00"),
    item("Headlamp assembly, left", None, None, None, "$473.00"),
    item("Paint and blend", None, None, None, "$481.00"),
], None, "$1,534.00", validity=("valid for 30 days", "P30D"), payment="Payment due at vehicle pickup."))

doc("oodc-28", "US", "wholesale bakery order with case packs", ["case-pack units", "subtotal labelled 'Merchandise'"], """
Golden Crust Wholesale Bakery
Quote GCB-3021 · Dec 10, 2026 · Prices in USD

Sourdough loaf, 24 oz          10 cases (12/case)   $33.60/case    $336.00
Brioche buns, 4 in             15 cases (24/case)   $21.60/case    $324.00
Croissant, butter, frozen       8 cases (60/case)   $58.80/case    $470.40
Cinnamon roll, frozen           6 cases (48/case)   $52.80/case    $316.80

Merchandise                                                       $1,447.20
Delivery                                                             $45.00
Order total                                                       $1,492.20

Pricing held through January 15, 2027. Terms: net 15.
""", label("Golden Crust Wholesale Bakery", "GCB-3021", ("Dec 10, 2026", "2026-12-10"), "USD", [
    item("Sourdough loaf, 24 oz", "10", None, "$33.60", "$336.00"),
    item("Brioche buns, 4 in", "15", None, "$21.60", "$324.00"),
    item("Croissant, butter, frozen", "8", None, "$58.80", "$470.40"),
    item("Cinnamon roll, frozen", "6", None, "$52.80", "$316.80"),
    item("Delivery", None, None, None, "$45.00"),
], None, "$1,492.20", validity=("held through January 15, 2027", "2027-01-15"), payment="net 15."))

doc("oodc-29", "US", "photography package as bullet points", ["bullets with prices at the end", "deposit in terms"], """
LUMEN & LARK PHOTOGRAPHY
Wedding Collection Quote  LL-2027-044
Prepared December 8, 2026 for Maya & Jordan

• 8 hours of coverage, two photographers ............ $3,600.00
• Engagement session (1 hour) ......................... $450.00
• Heirloom album, 30 spreads .......................... $1,150.00
• Online gallery with print store ........................ $0.00

Collection total: $5,200.00

A $1,000 retainer and signed contract reserve your date; the balance is due 30 days before the wedding.
This quote is valid for 21 days.
""", label("LUMEN & LARK PHOTOGRAPHY", "LL-2027-044", ("December 8, 2026", "2026-12-08"), None, [
    item("8 hours of coverage, two photographers", None, None, None, "$3,600.00"),
    item("Engagement session (1 hour)", None, None, None, "$450.00"),
    item("Heirloom album, 30 spreads", None, None, None, "$1,150.00"),
    item("Online gallery with print store", None, None, None, "$0.00"),
], None, "$5,200.00", validity=("valid for 21 days", "P21D"),
    payment="A $1,000 retainer and signed contract reserve your date; the balance is due 30 days before the wedding."))

doc("oodc-30", "US", "industrial parts quote with lead times and a long table", ["lead-time column", "nine rows"], """
MIDLAND BEARING & POWER TRANSMISSION
Quotation Q-118204          Date: 12/10/2026
Customer: Prairie Grain Co-op       Ship via: best way

Ln  Part number        Description                    Qty   Unit     Lead     Ext. price
1   6205-2RS           Ball bearing, sealed            40   $6.85    stock      $274.00
2   6308-ZZ            Ball bearing, shielded          12   $18.40   stock      $220.80
3   UCP208-24          Pillow block, 1-1/2 in           6   $42.75   1 wk       $256.50
4   B48                V-belt                          20   $11.90   stock      $238.00
5   3V-600             Wedge belt                      10   $14.25   2 wks      $142.50
6   40-1R              Roller chain, 10 ft              4   $36.60   stock      $146.40
7   H-1610             Taper bushing                    8   $22.30   1 wk       $178.40
8   SK-2-3/8           QD bushing                       5   $31.10   stock      $155.50
9   ZZ-GRS             Grease, 14 oz tube              24    $5.95   stock      $142.80

                                                        Quote total            $1,754.90

Prices firm 30 days. Terms net 30, FOB our warehouse.
""", label("MIDLAND BEARING & POWER TRANSMISSION", "Q-118204", ("12/10/2026", "2026-12-10"), None, [
    item("Ball bearing, sealed", "40", None, "$6.85", "$274.00"),
    item("Ball bearing, shielded", "12", None, "$18.40", "$220.80"),
    item("Pillow block, 1-1/2 in", "6", None, "$42.75", "$256.50"),
    item("V-belt", "20", None, "$11.90", "$238.00"),
    item("Wedge belt", "10", None, "$14.25", "$142.50"),
    item("Roller chain, 10 ft", "4", None, "$36.60", "$146.40"),
    item("Taper bushing", "8", None, "$22.30", "$178.40"),
    item("QD bushing", "5", None, "$31.10", "$155.50"),
    item("Grease, 14 oz tube", "24", None, "$5.95", "$142.80"),
], None, "$1,754.90", validity=("firm 30 days", "P30D"), payment="Terms net 30, FOB our warehouse."))


def main() -> None:
    entries = []
    for id_, locale, layout, hard_cases, body, lab in DOCS:
        (HERE / f"{id_}.doc.txt").write_text(body, encoding="utf-8")
        (HERE / f"{id_}.label.json").write_text(json.dumps(lab, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        entries.append({"id": id_, "layout": layout, "hard_cases": hard_cases, "locale": locale,
                        "expected_check_failures": []})
    manifest = {"description": "Out-of-distribution set C: 30 more quotations written by hand on 2026-12-10, before "
                               "any work aimed at line items or totals (docs/ood.md). All suppliers, people, "
                               "addresses and prices are fictional. Never used for training or prompt tuning.",
                "seeds": entries}
    (HERE / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(entries)} documents to {HERE}")


if __name__ == "__main__":
    main()
