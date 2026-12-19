# IDs accepted on unmarked files

[Report](README.md) · [Every detection](evidence/detections.csv) · [Accepted CSV](evidence/accepted.csv) · [Offline viewer](TrustMarkID-unmarked-jpeg-series.html)

Each row is a false positive. A seed identifies the same source across all eight encodings. Strings use JSON escapes to preserve spaces and control characters. The four version bits are the raw Adobe field. The protected prefix contains the recovered scheme selector and type tag. The distance counts differences across the 96 protected positions only.

## PNG

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001430 | text | BCH_4 | <code>1010</code> | <code>1001</code> | UInt64 | <code>"9689887175558879384"</code> | 4/4 | 4 | 2 + 2 |
| 25001685 | shapes | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"-Y&#92;u000e{spo,cQ"</code> | 3/3 | 3 | 2 + 1 |
| 25004095 | texture | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"&#92;"&#92;u0001&#92;u0017&#92;u001d2z)L&#92;u0010"</code> | 4/4 | 4 | 3 + 1 |
| 25004459 | texture | BCH_4 | <code>1010</code> | <code>1001</code> | UInt64 | <code>"7671526442722517657"</code> | 4/4 | 4 | 4 + 0 |
| 25004759 | texture | BCH_4 | <code>1110</code> | <code>1011</code> | ASCII7 | <code>"i-MX&#91;B&#124;m="</code> | 4/4 | 4 | 3 + 1 |
| 25006096 | rings | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"15185002763303406332"</code> | 3/4 | 3 | 2 + 1 |
| 25006581 | shapes | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"K&#92;u0012&#92;f^90uHm"</code> | 4/4 | 4 | 4 + 0 |
| 25007140 | rings | BCH_4 | <code>0110</code> | <code>1011</code> | ASCII7 | <code>"J&#92;n&#92;u0015x&#96;11i&#92;u001c"</code> | 4/4 | 4 | 3 + 1 |
| 25007570 | text | BCH_4 | <code>1110</code> | <code>1011</code> | ASCII7 | <code>"H^&#92;u0018Xkh&#92;u001d&#92;b}"</code> | 4/4 | 4 | 2 + 2 |
| 25009390 | text | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"QYP^COJPVF^MHY"</code> | 3/3 | 3 | 1 + 2 |

## JPEG 75

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001005 | shapes | BCH_4 | <code>1010</code> | <code>1001</code> | UInt64 | <code>"1607966413646133913"</code> | 4/4 | 4 | 4 + 0 |
| 25001355 | texture | BCH_3 | <code>0011</code> | <code>1111</code> | ASCII7 | <code>"&#92;u0005G$Vqlb&#42;X,"</code> | 3/3 | 3 | 3 + 0 |
| 25001437 | shapes | BCH_4 | <code>1010</code> | <code>1001</code> | UInt64 | <code>"11449316345299176091"</code> | 4/4 | 4 | 2 + 2 |
| 25001503 | texture | BCH_4 | <code>0110</code> | <code>1011</code> | ASCII7 | <code>"i&#92;u0011Q&#92;u007fx0.f&#92;u0003"</code> | 4/4 | 4 | 2 + 2 |
| 25004217 | shapes | BCH_4 | <code>0010</code> | <code>1011</code> | ASCII7 | <code>"%8&#92;u0004&#92;u001e&#92;u0015@o&#124;Z"</code> | 4/4 | 4 | 3 + 1 |
| 25004554 | text | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"S8Gq(P&lt;xL{"</code> | 3/3 | 3 | 3 + 0 |
| 25005209 | shapes | BCH_4 | <code>1010</code> | <code>1001</code> | UInt64 | <code>"10840175067181934182"</code> | 4/4 | 4 | 4 + 0 |
| 25005416 | rings | BCH_5 | <code>1001</code> | <code>0111</code> | ASCII7 | <code>"&#91;&#92;u0002w&#92;u0001i#a&#92;u0010"</code> | 5/5 | 5 | 4 + 1 |
| 25005471 | texture | BCH_3 | <code>0011</code> | <code>1100</code> | ASCII5 | <code>"B&#92;&#92;GCQURZRK@JT"</code> | 3/3 | 3 | 3 + 0 |
| 25007394 | text | BCH_3 | <code>1111</code> | <code>1100</code> | ASCII5 | <code>"QIOJYAAD&#91;DCAU^"</code> | 3/3 | 3 | 3 + 0 |
| 25007924 | rings | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"QXRWKPKHN&#92;&#92;AS&#92;&#92;@"</code> | 3/3 | 3 | 3 + 0 |
| 25007990 | text | BCH_4 | <code>0010</code> | <code>1011</code> | ASCII7 | <code>"XVJLj3a&#92;u0013&#92;r"</code> | 4/4 | 4 | 3 + 1 |
| 25009102 | text | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"HV^jxk&#92;u0013@l"</code> | 4/4 | 4 | 3 + 1 |
| 25009295 | texture | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"&#92;u0013E5&#92;u0012&#96;'+&#92;u0010B~"</code> | 2/3 | 2 | 2 + 0 |
| 25009372 | rings | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"&#92;u0005&#92;u001dv&#92;u00125P%s@/"</code> | 3/3 | 3 | 1 + 2 |

## JPEG 50

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000484 | rings | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"RTI&#91;E^S@QL@JXX"</code> | 3/3 | 3 | 3 + 0 |
| 25000584 | rings | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"HBXNRG@QTJKIXD"</code> | 3/3 | 3 | 3 + 0 |
| 25001057 | shapes | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"@&#92;u0007d&#92;u0005t&#92;u0018Mri"</code> | 4/4 | 4 | 3 + 1 |
| 25001618 | text | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"R&#92;u0002d'Mi2#H?"</code> | 3/3 | 3 | 2 + 1 |
| 25003318 | text | BCH_3 | <code>0011</code> | <code>1100</code> | ASCII5 | <code>"PXMRJAHNCCPKPM"</code> | 3/3 | 3 | 2 + 1 |
| 25003833 | shapes | BCH_3 | <code>0011</code> | <code>1111</code> | ASCII7 | <code>"j+&amp;IV&#95;+&#96;V "</code> | 3/3 | 3 | 1 + 2 |
| 25005999 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"a&#42;H&#92;u0007&#92;u0002&#92;bW&#124;^&#92;u001a"</code> | 3/3 | 3 | 3 + 0 |
| 25006171 | texture | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"C&#92;u0017t:z&#92;u0012%,H;"</code> | 3/3 | 3 | 2 + 1 |
| 25006256 | rings | BCH_3 | <code>0011</code> | <code>1100</code> | ASCII5 | <code>"QG&#93;^S&#93;&#91;FADHIXT"</code> | 3/3 | 3 | 0 + 3 |
| 25006991 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"f&#92;&#92;V&#92;u0010RETf&#92;u007f&#92;u001e"</code> | 3/3 | 3 | 2 + 1 |
| 25007240 | rings | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"w&amp;&#91;&#92;u0015&#92;u0010&#92;u0010&#92;bt&#95;&#92;t"</code> | 3/3 | 3 | 3 + 0 |
| 25007645 | shapes | BCH_3 | <code>0011</code> | <code>1111</code> | ASCII7 | <code>"D&#92;u0010F&#92;u0018IT5c4x"</code> | 3/3 | 3 | 3 + 0 |
| 25007809 | shapes | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"1137727745092895533"</code> | 4/4 | 4 | 4 + 0 |
| 25007826 | text | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"9634008861221877997"</code> | 4/4 | 4 | 4 + 0 |
| 25009203 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"$&#92;u001adDQ&#92;u001b:&#92;u0002C&#92;r"</code> | 3/3 | 3 | 2 + 1 |

## JPEG 30

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000463 | texture | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"YZ&#92;u0005l!)&#92;"&#92;u0006&#92;r&#92;u000f"</code> | 3/3 | 3 | 2 + 1 |
| 25001124 | rings | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"O9&lt;u&#92;"P&#92;u000eR3&#92;u0004"</code> | 3/3 | 3 | 3 + 0 |
| 25002698 | text | BCH_4 | <code>0110</code> | <code>1011</code> | ASCII7 | <code>"QL&#92;u001c&#92;nm&#92;u00035n&#96;"</code> | 4/4 | 4 | 1 + 3 |
| 25003251 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"&#92;u000bk&#92;u0014xg?&#92;u0018&#92;u0010qL"</code> | 3/3 | 3 | 3 + 0 |
| 25006113 | shapes | BCH_4 | <code>1110</code> | <code>1011</code> | ASCII7 | <code>"TW&#95;j&gt;&#92;f5te"</code> | 4/4 | 4 | 2 + 2 |
| 25007376 | rings | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"&#92;u0004x@&#92;u001ccnTbp"</code> | 4/4 | 4 | 3 + 1 |
| 25007956 | rings | BCH_4 | <code>1110</code> | <code>1001</code> | UInt64 | <code>"14353246405479855353"</code> | 4/4 | 4 | 3 + 1 |
| 25008313 | shapes | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"'&#92;u000f9(s~&#92;u0015f'H"</code> | 3/3 | 3 | 3 + 0 |
| 25008471 | texture | BCH_3 | <code>1011</code> | <code>1100</code> | ASCII5 | <code>"K&#92;&#92;WKHD@TETJU^F"</code> | 3/3 | 3 | 3 + 0 |
| 25008694 | text | BCH_3 | <code>0011</code> | <code>1111</code> | ASCII7 | <code>"&#92;u0005&#92;u001b^&gt;&#92;t8&#93;&lt;W&#92;u001d"</code> | 3/3 | 3 | 3 + 0 |
| 25009043 | texture | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"s6&#92;u0017&#92;u0007&#92;u0018nfgqi"</code> | 3/3 | 3 | 3 + 0 |
| 25009681 | shapes | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"&#92;u0006eRojmKJY"</code> | 4/4 | 4 | 3 + 1 |

## JPEG 20

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000146 | text | BCH_4 | <code>0010</code> | <code>1011</code> | ASCII7 | <code>"&#92;u0003^&#92;f&#92;u001c0F0Qv"</code> | 4/4 | 4 | 0 + 4 |
| 25001929 | shapes | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"RIJW&#95;OEHD&#91;TAQ&#95;"</code> | 3/3 | 3 | 2 + 1 |
| 25002090 | text | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"EB&#92;u0004&#92;&#92;&#96;&#92;u00150&#92;u0010L"</code> | 4/4 | 4 | 2 + 2 |
| 25002195 | texture | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"12906658776091494027"</code> | 4/4 | 4 | 3 + 1 |
| 25002358 | text | BCH_4 | <code>1110</code> | <code>1011</code> | ASCII7 | <code>"oz&lt;H;j=Pu"</code> | 4/4 | 4 | 3 + 1 |
| 25003275 | texture | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"KOX&#92;&#92;h5&#92;u001em&#92;u0012K"</code> | 3/3 | 3 | 1 + 2 |
| 25005682 | text | BCH_4 | <code>1110</code> | <code>1001</code> | UInt64 | <code>"14213620794864990876"</code> | 4/4 | 4 | 2 + 2 |
| 25005780 | rings | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"}&#92;u001e(&#92;u000bbL&#92;r&#92;u0014(&#92;u0001"</code> | 3/3 | 3 | 1 + 2 |
| 25006415 | texture | BCH_4 | <code>0110</code> | <code>1011</code> | ASCII7 | <code>"6&#92;bU+GXp&#92;u0010~"</code> | 4/4 | 4 | 3 + 1 |
| 25006995 | texture | BCH_3 | <code>0011</code> | <code>1100</code> | ASCII5 | <code>"@ITVK&#91;IDTQF&#91;&#91;&#95;"</code> | 3/3 | 3 | 2 + 1 |
| 25008116 | rings | BCH_3 | <code>1011</code> | <code>1100</code> | ASCII5 | <code>"KOL&#91;AWLFH&#95;@&#91;R"</code> | 3/3 | 3 | 2 + 1 |
| 25008428 | rings | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"E6&#92;u007fnF&#92;u0002stiP"</code> | 3/3 | 3 | 3 + 0 |
| 25009323 | texture | BCH_3 | <code>0011</code> | <code>1100</code> | ASCII5 | <code>"AZ&#95;CQYUTGFYTDJ"</code> | 3/3 | 3 | 3 + 0 |
| 25009758 | text | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"14292017169243076861"</code> | 4/4 | 4 | 3 + 1 |
| 25009804 | rings | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"^Y@FFV&#92;&#92;AICJVIH"</code> | 3/3 | 3 | 3 + 0 |
| 25009919 | texture | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"&#92;u0005&#92;u0006&#92;u0004&#96;q&#92;n9&#92;u0002U&#92;u001e"</code> | 3/3 | 3 | 2 + 1 |

## JPEG 15

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000386 | text | BCH_4 | <code>1010</code> | <code>1001</code> | UInt64 | <code>"14010748521063926780"</code> | 4/4 | 4 | 3 + 1 |
| 25000715 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"B&#92;u0003&#92;r&#92;u00020;~&#92;u0007&#92;u0007v"</code> | 3/3 | 3 | 3 + 0 |
| 25001023 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"U0&#92;u0006&#92;u0000@dwCJv"</code> | 3/3 | 3 | 2 + 1 |
| 25001199 | texture | BCH_4 | <code>0010</code> | <code>1011</code> | ASCII7 | <code>",ZT&#92;u001c9&#42;GZ&#92;u0005"</code> | 4/4 | 4 | 0 + 4 |
| 25002190 | text | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"9356692417480639148"</code> | 4/4 | 4 | 3 + 1 |
| 25002514 | text | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"b&#92;u0016&#92;u0006LqKph&#93;"</code> | 4/4 | 4 | 2 + 2 |
| 25002623 | texture | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"VD&#95;^POPVCWNMNK"</code> | 3/3 | 3 | 2 + 1 |
| 25002747 | texture | BCH_4 | <code>1010</code> | <code>1001</code> | UInt64 | <code>"7045403954280851207"</code> | 3/4 | 3 | 3 + 0 |
| 25006570 | text | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"QA&#92;u0019&#92;u0007!&#92;t5p6&#92;u001d"</code> | 3/3 | 3 | 3 + 0 |
| 25007060 | rings | BCH_3 | <code>1111</code> | <code>1100</code> | ASCII5 | <code>"EMI&#95;GRBZ&#91;IHMVJ"</code> | 3/3 | 3 | 3 + 0 |
| 25009661 | shapes | BCH_3 | <code>0111</code> | <code>1110</code> | ASCII6 | <code>"1%DEF-=Q=GQ"</code> | 3/3 | 3 | 3 + 0 |

## JPEG 10

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001811 | texture | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"&#95;1E&#92;&#92;,&#42;9&gt;&#92;f&#92;u007f"</code> | 3/3 | 3 | 3 + 0 |
| 25001875 | texture | BCH_3 | <code>0011</code> | <code>1111</code> | ASCII7 | <code>"0?ck2&#92;u0013&#42;aeI"</code> | 3/3 | 3 | 3 + 0 |
| 25002975 | texture | BCH_4 | <code>0110</code> | <code>1011</code> | ASCII7 | <code>"!&#92;u0017e&#124;1.aZI"</code> | 4/4 | 4 | 2 + 2 |
| 25003297 | shapes | BCH_4 | <code>1010</code> | <code>1011</code> | ASCII7 | <code>"GN&#92;u0016vps&#92;u0015H&#92;u0018"</code> | 4/4 | 4 | 1 + 3 |
| 25003408 | rings | BCH_4 | <code>0110</code> | <code>1011</code> | ASCII7 | <code>"YY-X&#92;u0016X&#92;u0000&#92;u0014&#91;"</code> | 4/4 | 4 | 2 + 2 |
| 25004533 | shapes | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"AsB&amp;&amp;&#92;u0007/&#92;u0012&#92;&#92;&#92;u0006"</code> | 3/3 | 3 | 1 + 2 |
| 25005243 | texture | BCH_3 | <code>1011</code> | <code>1111</code> | ASCII7 | <code>"+&#92;u0007&#92;&#92;&#92;u0002v&#92;u001cP4Kd"</code> | 3/3 | 3 | 2 + 1 |
| 25006361 | shapes | BCH_4 | <code>1110</code> | <code>1001</code> | UInt64 | <code>"6795173113115624638"</code> | 4/4 | 4 | 4 + 0 |
| 25006408 | rings | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"11434303985446176592"</code> | 4/4 | 4 | 3 + 1 |
| 25006427 | texture | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>"%3AlQ6r&#92;u001bl~"</code> | 3/3 | 3 | 2 + 1 |
| 25006558 | text | BCH_4 | <code>0010</code> | <code>1011</code> | ASCII7 | <code>"X&#92;u001b&#124;&#92;u0014&#96;&#92;u0016$T0"</code> | 4/4 | 4 | 3 + 1 |
| 25007358 | text | BCH_4 | <code>1110</code> | <code>1011</code> | ASCII7 | <code>"~&#92;u0014&#124;JzC;&#96;}"</code> | 4/4 | 4 | 3 + 1 |
| 25007963 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"c&#92;u007f&#92;u0004&#92;u0013&#92;u0000%~ct&lt;"</code> | 3/3 | 3 | 2 + 1 |
| 25007971 | texture | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"M.5?Q+&#92;rC&#92;u0006V"</code> | 3/3 | 3 | 3 + 0 |
| 25008806 | text | BCH_3 | <code>1011</code> | <code>1100</code> | ASCII5 | <code>"Q&#93;L&#91;IWIEOVT^T&#93;"</code> | 3/3 | 3 | 3 + 0 |
| 25009256 | rings | BCH_4 | <code>1110</code> | <code>1001</code> | UInt64 | <code>"12900971097149764591"</code> | 4/4 | 4 | 2 + 2 |
| 25010188 | rings | BCH_3 | <code>0111</code> | <code>1100</code> | ASCII5 | <code>"OXQCU&#95;J&#93;&#95;@&#92;&#92;DII"</code> | 3/3 | 3 | 2 + 1 |

## JPEG 5

| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000231 | texture | BCH_3 | <code>0011</code> | <code>1111</code> | ASCII7 | <code>"G?&#93;Rp&#92;u0019sPKa"</code> | 3/3 | 3 | 2 + 1 |
| 25001662 | text | BCH_3 | <code>0011</code> | <code>1111</code> | ASCII7 | <code>"#Y:0&#92;u001d&#92;u0017&amp;&#93;W&#92;u0016"</code> | 3/3 | 3 | 3 + 0 |
| 25003716 | rings | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"9247629078987227915"</code> | 4/4 | 4 | 3 + 1 |
| 25003766 | text | BCH_3 | <code>0111</code> | <code>1111</code> | ASCII7 | <code>")&#92;u0016{&#92;ba+&#91;b&#95;&#92;b"</code> | 2/3 | 2 | 2 + 0 |
| 25004168 | rings | BCH_3 | <code>1011</code> | <code>1100</code> | ASCII5 | <code>"SRWOMKBFQCZEO&#91;"</code> | 3/3 | 3 | 3 + 0 |
| 25004738 | text | BCH_3 | <code>1111</code> | <code>1111</code> | ASCII7 | <code>"i&#92;u001e &#92;&#92;&#92;")ki&#92;u001e&#96;"</code> | 3/3 | 3 | 2 + 1 |
| 25009339 | texture | BCH_4 | <code>0110</code> | <code>1001</code> | UInt64 | <code>"9894608419602878131"</code> | 4/4 | 4 | 3 + 1 |
