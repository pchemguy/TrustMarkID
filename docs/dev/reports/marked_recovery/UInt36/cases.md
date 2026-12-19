# UInt36 wrong IDs

[Type report](README.md) | [Case data](wrong.csv)

Expected and recovered values are JSON strings. Errors compare the original 96 protected positions with the model decisions. Distance compares those decisions with the recovered codeword. A retained row passes both proposed checks. The version field contains all four raw bits.

## PNG

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25006127 | BCH_SUPER | <code>"18927601800"</code> | UInt64 | <code>"16614560271489996584"</code> | <code>0010</code> | 16 | 4/4 | no |

## JPEG 75

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001671 | BCH_SUPER | <code>"30726869752"</code> | UInt64 | <code>"6662838564430584702"</code> | <code>1010</code> | 21 | 4/4 | no |

## JPEG 30

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25004507 | BCH_SUPER | <code>"61761214541"</code> | ASCII7 | <code>"&#92;u0003&#92;rrX7!%&#92;u0011rO"</code> | <code>0011</code> | 27 | 3/3 | no |
| 25006627 | BCH_SUPER | <code>"32686280121"</code> | ASCII5 | <code>"CKHOFXDQN@CD&#93;F"</code> | <code>1111</code> | 50 | 3/3 | no |

## JPEG 20

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25002287 | BCH_SUPER | <code>"1225962880"</code> | ASCII7 | <code>"&#92;u0006.&#92;u00159,#)&#92;u0018^:"</code> | <code>1011</code> | 26 | 3/3 | no |
| 25003855 | BCH_SUPER | <code>"65051829908"</code> | ASCII7 | <code>"ARM&#42;Z&#92;u0012&#92;u001b,a#"</code> | <code>1011</code> | 41 | 3/3 | no |
| 25006699 | BCH_SUPER | <code>"50936971297"</code> | UInt64 | <code>"14665811181699076276"</code> | <code>0010</code> | 47 | 4/4 | no |
| 25006782 | BCH_SUPER | <code>"16071430603"</code> | UInt64 | <code>"13539765797929915292"</code> | <code>0010</code> | 23 | 4/4 | no |
| 25008055 | BCH_SUPER | <code>"16299853692"</code> | UInt64 | <code>"3222396279581550341"</code> | <code>0010</code> | 17 | 4/4 | no |
| 25008287 | BCH_SUPER | <code>"40867167659"</code> | ASCII7 | <code>"Qo&lt;&lt;Dt&#124;:&#92;b?"</code> | <code>0111</code> | 41 | 3/3 | no |
| 25009375 | BCH_SUPER | <code>"11488781083"</code> | ASCII7 | <code>"M&#36;&#92;u0005&#92;u0003!EIBf"</code> | <code>0010</code> | 35 | 3/4 | yes |

## JPEG 15

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000219 | BCH_SUPER | <code>"30754332778"</code> | ASCII5 | <code>"YU&#93;OWMRNLQNCLI"</code> | <code>0011</code> | 49 | 3/3 | no |
| 25002983 | BCH_SUPER | <code>"17331433382"</code> | UInt64 | <code>"5808634165672789170"</code> | <code>0010</code> | 35 | 4/4 | no |
| 25003656 | BCH_SUPER | <code>"11762650678"</code> | UInt64 | <code>"3454785258522726410"</code> | <code>0010</code> | 11 | 4/4 | no |

## JPEG 10

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25002498 | BCH_SUPER | <code>"39489589563"</code> | ASCII5 | <code>"NBF&#91;QCPD&#91;NI@GR"</code> | <code>0111</code> | 46 | 3/3 | no |
| 25002506 | BCH_SUPER | <code>"3505761618"</code> | ASCII7 | <code>"HjL}p&#92;u0000(1uy"</code> | <code>0111</code> | 51 | 3/3 | no |
| 25004624 | BCH_SUPER | <code>"39544272427"</code> | UInt64 | <code>"10472236303245445916"</code> | <code>0110</code> | 11 | 4/4 | no |
| 25004634 | BCH_SUPER | <code>"29591150987"</code> | ASCII7 | <code>"?&#92;u001a&#92;u007fOm&#92;&#92;K&#92;u0014&#92;u001c&#92;u0015"</code> | <code>0011</code> | 44 | 3/3 | no |
| 25009349 | BCH_SUPER | <code>"51491245399"</code> | ASCII7 | <code>"A&#92;u0018&#92;u000e71!t0&#92;r&gt;"</code> | <code>0111</code> | 47 | 3/3 | no |
| 25009359 | BCH_SUPER | <code>"62854929479"</code> | UInt64 | <code>"822999250297825846"</code> | <code>1010</code> | 34 | 4/4 | no |

## JPEG 5

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25003283 | BCH_SUPER | <code>"63023488015"</code> | ASCII7 | <code>"x3C.-56Wk"</code> | <code>1010</code> | 44 | 4/4 | no |
| 25003660 | BCH_SUPER | <code>"16717855149"</code> | ASCII7 | <code>"&#92;u0016&#92;u000eK&#92;u0016DMul&#92;u0006"</code> | <code>1110</code> | 49 | 4/4 | no |
| 25004276 | BCH_SUPER | <code>"301263463"</code> | ASCII6 | <code>"L-WLXA&#92;"&#92;&#92;RF"</code> | <code>1010</code> | 52 | 4/4 | no |
| 25004341 | BCH_SUPER | <code>"2363201118"</code> | ASCII5 | <code>"ZBN^Z&#91;MFKC&#91;&#93;GC"</code> | <code>0011</code> | 32 | 3/3 | no |
| 25005120 | BCH_SUPER | <code>"31770308948"</code> | ASCII5 | <code>"KPDJWTEMIHYKVP"</code> | <code>0111</code> | 45 | 3/3 | no |
| 25005337 | BCH_SUPER | <code>"54221285426"</code> | ASCII7 | <code>"S&#92;u0017-4an&#92;u0003Ff&#95;"</code> | <code>0011</code> | 41 | 2/3 | yes |
| 25005966 | BCH_SUPER | <code>"56338720782"</code> | ASCII7 | <code>"JAv^R&#92;u00038AI,"</code> | <code>0111</code> | 52 | 3/3 | no |
| 25006101 | BCH_SUPER | <code>"23207627209"</code> | ASCII7 | <code>"&#92;u0013&#92;f'm)&#92;u0007&#92;u001bf&#124;"</code> | <code>0010</code> | 42 | 4/4 | no |
| 25009687 | BCH_SUPER | <code>"33326743914"</code> | ASCII7 | <code>"&#95;N&#92;&#92;&#92;u001c(&#92;bvl&#92;u0011"</code> | <code>1110</code> | 61 | 3/4 | no |
