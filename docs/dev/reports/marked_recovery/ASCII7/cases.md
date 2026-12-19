# ASCII7 wrong IDs

[Type report](README.md) | [Case data](wrong.csv)

Expected and recovered values are JSON strings. Errors compare the original 96 protected positions with the model decisions. Distance compares those decisions with the recovered codeword. A retained row passes both proposed checks. The version field contains all four raw bits.

## PNG

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25002131 | BCH_4 | <code>"xbZaIKj66"</code> | ASCII7 | <code>"zjraXO;'6"</code> | <code>1010</code> | 17 | 4/4 | no |
| 25000259 | BCH_3 | <code>"xNmMv6zEM4"</code> | ASCII7 | <code>"~DYOT&#92;u000epIi&#92;u0014"</code> | <code>1011</code> | 20 | 3/3 | no |
| 25000659 | BCH_3 | <code>"xxVCCN67OE"</code> | ASCII7 | <code>"z&#124;vEIF6wMA"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25000771 | BCH_3 | <code>"xXz8ybRCf1"</code> | ASCII7 | <code>"xir89&#92;"RBf1"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25001523 | BCH_3 | <code>"xqrYcBEYuz"</code> | ASCII7 | <code>"y#p&#91;c&#92;u0002aYux"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25001947 | BCH_3 | <code>"xBb1xF0kyV"</code> | ASCII7 | <code>"k&#96;cGzd5k&#92;u007f&#92;u0016"</code> | <code>0011</code> | 24 | 3/3 | no |
| 25002463 | BCH_3 | <code>"x4VwHxzbiq"</code> | ASCII7 | <code>"&#124;4t?XIPf/q"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25002891 | BCH_3 | <code>"xsXnp5sfgi"</code> | ASCII7 | <code>"xb&#92;u0010n053&#36;Wi"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25003115 | BCH_3 | <code>"xJ5kfrFSDJ"</code> | ASCII7 | <code>"&#124;B=cfp&#42;&#91;DJ"</code> | <code>0011</code> | 15 | 2/3 | yes |
| 25003887 | BCH_3 | <code>"xYvd7qbo0x"</code> | ASCII7 | <code>"HY&#96;d?zjorv"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25005715 | BCH_3 | <code>"xwKCvEcPH8"</code> | ASCII7 | <code>"ywKW&#96;AlR&#92;u001c8"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25006619 | BCH_3 | <code>"xqOLJnbMzl"</code> | ASCII7 | <code>"&lt;a&#95;MNNaMzL"</code> | <code>1111</code> | 12 | 3/3 | no |
| 25006931 | BCH_3 | <code>"xtmokwuyDW"</code> | ASCII7 | <code>"&#124;&#92;u0014}mj7yyTc"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25007015 | BCH_3 | <code>"xOi0QfnQ3g"</code> | ASCII7 | <code>"8M&#96;&#96;UlnQ;c"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25007235 | BCH_3 | <code>"xlfc8ux8TD"</code> | ASCII5 | <code>"VOLS&#95;NH&#91;&#93;PLFP&#92;&#92;"</code> | <code>1111</code> | 24 | 3/3 | no |
| 25008139 | BCH_3 | <code>"xIlT1hBIcV"</code> | ASCII7 | <code>"lIdT%j&#92;u0002A@V"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25009043 | BCH_3 | <code>"xGoAUpO1X8"</code> | ASCII7 | <code>"xG-&#92;u0003S&#92;u0018F3&#92;u001aX"</code> | <code>1011</code> | 17 | 3/3 | no |
| 25009055 | BCH_3 | <code>"xlFYi4coaL"</code> | ASCII7 | <code>"{&#36;FIs4s&#95;&#96;l"</code> | <code>0011</code> | 15 | 2/3 | yes |
| 25009443 | BCH_3 | <code>"xRLJdj21yz"</code> | ASCII7 | <code>"qv N&#92;u0012&#92;t&#92;u0006&#92;u0012yv"</code> | <code>0111</code> | 26 | 3/3 | no |
| 25009463 | BCH_3 | <code>"xrRFoqlLGz"</code> | ASCII7 | <code>"hrR&#36;MqlMG&#92;u001a"</code> | <code>0011</code> | 7 | 3/3 | no |

## JPEG 75

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25009795 | BCH_SUPER | <code>"xco5M"</code> | ASCII7 | <code>" eo5&#92;u0007gc&lt;"</code> | <code>0001</code> | 14 | 5/5 | no |
| 25004763 | BCH_4 | <code>"xhKOfjPxS"</code> | ASCII7 | <code>")nKNf+RyS"</code> | <code>0010</code> | 14 | 4/4 | no |
| 25004891 | BCH_4 | <code>"x2vr66TQj"</code> | ASCII7 | <code>"ic}v=6Ugz"</code> | <code>0010</code> | 21 | 4/4 | no |
| 25006743 | BCH_4 | <code>"xRAgsVqqL"</code> | ASCII7 | <code>"xFamrSsQD&#96;"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25008503 | BCH_4 | <code>"x3vokmvyu"</code> | ASCII7 | <code>":7V/j}uyE"</code> | <code>0010</code> | 14 | 4/4 | no |
| 25009195 | BCH_4 | <code>"x2woaKJjx"</code> | ASCII7 | <code>"J;g&gt;A&#92;rBjy&#92;u007f"</code> | <code>1011</code> | 20 | 3/3 | no |
| 25000623 | BCH_3 | <code>"xUHBVdWeIK"</code> | ASCII5 | <code>"&#95;A&#91;PHJ&#95;YEOR&#93;ZC"</code> | <code>1011</code> | 12 | 3/3 | no |
| 25000919 | BCH_3 | <code>"x8crTwbYxW"</code> | ASCII7 | <code>"z}'&#92;u007f&#92;u0014os@ZE"</code> | <code>0011</code> | 25 | 3/3 | no |
| 25001015 | BCH_3 | <code>"xdhJFLChDc"</code> | ASCII7 | <code>"xl:JF&#92;fS&#92;bas"</code> | <code>0111</code> | 16 | 3/3 | no |
| 25002303 | BCH_3 | <code>"xg2j5Q9gB6"</code> | ASCII7 | <code>"p!2ytAyGF7"</code> | <code>1011</code> | 19 | 3/3 | no |
| 25003115 | BCH_3 | <code>"xJ5kfrFSDJ"</code> | ASCII7 | <code>"&#124;B=cfp&#42;&#91;DJ"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25003827 | BCH_3 | <code>"xt4dxJPztQ"</code> | ASCII7 | <code>"id&#124;dyb&#92;&#92;f&#92;&#92;&#95;"</code> | <code>0011</code> | 24 | 3/3 | no |
| 25004415 | BCH_3 | <code>"x58uXNxq87"</code> | ASCII7 | <code>"Y&#124;&#92;u0018uY.&#124;m&lt;&#92;u007f"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25004703 | BCH_3 | <code>"xiCu2lF0Yx"</code> | ASCII7 | <code>"hYvp;&#92;fI&#96;yQ"</code> | <code>1011</code> | 30 | 3/3 | no |
| 25004727 | BCH_3 | <code>"xy4rUEGOmJ"</code> | ASCII7 | <code>"h{0VMUEMDK"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25004847 | BCH_3 | <code>"xNqob1l3p0"</code> | ASCII5 | <code>"^LHLICXLBXANW&#92;&#92;"</code> | <code>0011</code> | 32 | 3/3 | no |
| 25005567 | BCH_3 | <code>"xU0BpRlwwa"</code> | ASCII7 | <code>"8WpJ}Rnwwe"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25007047 | BCH_3 | <code>"xg6xhTA5JB"</code> | ASCII7 | <code>"&#124;o;zhU@7zB"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25009887 | BCH_3 | <code>"xSJV4Jbwqx"</code> | ASCII5 | <code>"BGGNAQVCVT&#91;^NX"</code> | <code>0111</code> | 21 | 3/3 | no |

## JPEG 50

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001243 | BCH_3 | <code>"xcmvbRRFSV"</code> | ASCII5 | <code>"JF&#91;FBKRVN@&#91;JBL"</code> | <code>1011</code> | 34 | 3/3 | no |
| 25003066 | BCH_3 | <code>"x8aRe3b0u6"</code> | ASCII7 | <code>"X:&#96;&#96;e3b0w&#92;u0016"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25003067 | BCH_3 | <code>"xmG87HXdPQ"</code> | ASCII7 | <code>"xgG87H{DPB"</code> | <code>0111</code> | 9 | 3/3 | no |
| 25004883 | BCH_3 | <code>"xmkscOvUnn"</code> | ASCII7 | <code>"xe&#92;tr;OpTl~"</code> | <code>0011</code> | 22 | 3/3 | no |
| 25005223 | BCH_3 | <code>"xUpYmS3WsN"</code> | ASCII7 | <code>",U&#92;u0003x 77Ssl"</code> | <code>0111</code> | 24 | 3/3 | no |
| 25005787 | BCH_3 | <code>"x0AGJSxcgJ"</code> | ASCII7 | <code>"p&#92;u0011KGz&#92;u0013&gt;hwd"</code> | <code>0011</code> | 24 | 3/3 | no |
| 25006051 | BCH_3 | <code>"xnFSDrCNwR"</code> | ASCII7 | <code>"poJ&#92;u0017fr&#92;u0002Dur"</code> | <code>1011</code> | 13 | 3/3 | no |
| 25008871 | BCH_3 | <code>"xHfbaSoPjL"</code> | ASCII7 | <code>"lhmt2RgBj&#92;f"</code> | <code>0111</code> | 25 | 3/3 | no |

## JPEG 30

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25004379 | BCH_SUPER | <code>"xeekK"</code> | ASCII7 | <code>"{&#92;u0015m{;&#92;u0015Y2"</code> | <code>0001</code> | 30 | 5/5 | no |
| 25003938 | BCH_5 | <code>"xPhvIo3E"</code> | ASCII7 | <code>"&#92;u0018AH&#124;I&#92;u007f7EMw"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25008527 | BCH_5 | <code>"xlF4hByh"</code> | ASCII6 | <code>"RKX0W8!BR,L"</code> | <code>0011</code> | 33 | 3/3 | no |
| 25000522 | BCH_4 | <code>"xtTxz1pGX"</code> | ASCII7 | <code>"x&#124;&#92;&#92;&#124;z XWZ"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25006031 | BCH_4 | <code>"xHPBHqt9g"</code> | ASCII7 | <code>"l&#92;u001cICJ=w{G"</code> | <code>0110</code> | 29 | 4/4 | no |
| 25009959 | BCH_4 | <code>"xaZBX7zYU"</code> | ASCII6 | <code>"&lt;Y&#91;2C(&amp;VC"</code> | <code>0001</code> | 38 | 5/5 | no |
| 25000046 | BCH_3 | <code>"xgXn1c8Lnu"</code> | ASCII7 | <code>"hg&#93;f1c8Hnu"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25000447 | BCH_3 | <code>"xdetTxzMKt"</code> | ASCII7 | <code>"nZm}w&#92;u000b0&#92;u0015G&#92;u001c"</code> | <code>0111</code> | 39 | 3/3 | no |
| 25000723 | BCH_3 | <code>"x8dVVWDtip"</code> | ASCII5 | <code>"ZETRL&#93;VK&#93;M&#91;ESD"</code> | <code>0111</code> | 26 | 3/3 | no |
| 25001650 | BCH_3 | <code>"x5BvihZX2R"</code> | ASCII7 | <code>"&gt;5RviLRX&#92;u001aR"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25002018 | BCH_3 | <code>"xa4mitoDnl"</code> | ASCII7 | <code>"zq&#92;u0014mivoMnl"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25002850 | BCH_3 | <code>"x2AsccXeo6"</code> | ASCII7 | <code>"x2&#92;u0015wccXE?6"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25003254 | BCH_3 | <code>"xdcmrEzO4i"</code> | ASCII7 | <code>"klcm2Ez/4i"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25003994 | BCH_3 | <code>"xbuKtpo0Qp"</code> | ASCII7 | <code>"Xb5ItT. Qv"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25004710 | BCH_3 | <code>"xpjY8tYKQp"</code> | ASCII7 | <code>"xrjY&lt;tYkQp"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004890 | BCH_3 | <code>"xhBKGYM5gN"</code> | ASCII7 | <code>"Xh@KGYe5Gn"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25005222 | BCH_3 | <code>"xgdWeqxAKt"</code> | ASCII7 | <code>"YgdWeqmACd"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25005538 | BCH_3 | <code>"xiSLWN6pI3"</code> | ASCII7 | <code>"xqSLWL6&#92;u001dI&#92;u0013"</code> | <code>0111</code> | 6 | 3/3 | no |
| 25007846 | BCH_3 | <code>"xSNOjF2NYy"</code> | ASCII7 | <code>"xsJojF2^Yy"</code> | <code>1011</code> | 4 | 3/3 | no |
| 25008314 | BCH_3 | <code>"xoqq6KL8DP"</code> | ASCII7 | <code>"ugqq6J&#92;f8DT"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25008394 | BCH_3 | <code>"xJgJ2XiUCw"</code> | ASCII7 | <code>"yKgJ&#92;u0012&#92;u0019iUCW"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25008874 | BCH_3 | <code>"xlx5sisgzu"</code> | ASCII7 | <code>"9LX&#92;u0015skCozu"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25009693 | BCH_3 | <code>"xfvn50qMQP"</code> | ASCII7 | <code>"xfv{5ppUSP"</code> | <code>0111</code> | 5 | 3/3 | no |
| 25009898 | BCH_3 | <code>"xb3Pfq7UkA"</code> | ASCII7 | <code>"8b3Xf13&#92;u001dkA"</code> | <code>0011</code> | 4 | 3/3 | no |

## JPEG 20

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001875 | BCH_5 | <code>"xbYqHtse"</code> | ASCII6 | <code>"&gt;&#92;"-MG'YYD&#36;&#93;"</code> | <code>0111</code> | 47 | 3/3 | no |
| 25002938 | BCH_5 | <code>"xd4gk9F5"</code> | ASCII7 | <code>"xl?wkyN&#92;u0005"</code> | <code>1001</code> | 12 | 5/5 | no |
| 25000896 | BCH_4 | <code>"xVLPMKOJr"</code> | UInt64 | <code>"12779633582602176645"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25002236 | BCH_4 | <code>"xCO7nTbFg"</code> | ASCII7 | <code>"pCO?fVFFg"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25002278 | BCH_4 | <code>"xszax5JPE"</code> | ASCII7 | <code>"irxa(&#92;u0015JpD"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25002800 | BCH_4 | <code>"xSmgzO8oq"</code> | ASCII7 | <code>"xSlgr&#95;8nQ"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25003477 | BCH_4 | <code>"xm8Neuf5k"</code> | ASCII7 | <code>"hk8Nutf=k"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25004686 | BCH_4 | <code>"xbI2SVJ7Y"</code> | ASCII7 | <code>"xw{6SG&#92;n3&#93;"</code> | <code>1010</code> | 21 | 4/4 | no |
| 25005211 | BCH_4 | <code>"x2SutlkCr"</code> | ASCII7 | <code>"&#91;&#92;"q}Z&#92;"bD{&#92;u000b"</code> | <code>0111</code> | 30 | 3/3 | no |
| 25005878 | BCH_4 | <code>"x0TSiX7yG"</code> | ASCII7 | <code>"x8T&#92;u0013&#96;Z6{C"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25005974 | BCH_4 | <code>"xc4DEbcAe"</code> | ASCII7 | <code>"xc=EI&#92;u0006g&#92;u0001l"</code> | <code>0010</code> | 12 | 4/4 | no |
| 25009174 | BCH_4 | <code>"x4Ei9Don9"</code> | ASCII7 | <code>"x4ai9GOlq"</code> | <code>0010</code> | 13 | 4/4 | no |
| 25000025 | BCH_3 | <code>"xtLYzsbhld"</code> | ASCII7 | <code>"x&lt;L&#93;zsjhld"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25000146 | BCH_3 | <code>"x9i06ttmQB"</code> | ASCII7 | <code>"&#92;u001a))52ddmQZ"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25000256 | BCH_3 | <code>"xERDD5Pfpy"</code> | ASCII7 | <code>"x&#92;u0005T&#92;rD7PfRy"</code> | <code>1011</code> | 8 | 3/3 | no |
| 25000416 | BCH_3 | <code>"xHSHCgMD8p"</code> | ASCII7 | <code>"xlQ&#92;&#92;&#92;u0001oE&#36;80"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25000714 | BCH_3 | <code>"xyMPZUSW4J"</code> | ASCII7 | <code>"x9m&#92;u0010&#92;u001aTSWtk"</code> | <code>0111</code> | 8 | 3/3 | no |
| 25000998 | BCH_3 | <code>"xUJrRPoAMH"</code> | ASCII7 | <code>"xQJrPPNA&#92;rH"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25001297 | BCH_3 | <code>"xhQPTQIvMd"</code> | ASCII7 | <code>"xlQPTPIvOT"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25001320 | BCH_3 | <code>"xtlykiOCcS"</code> | ASCII7 | <code>"&#124;xlqki/AcS"</code> | <code>1011</code> | 8 | 3/3 | no |
| 25001440 | BCH_3 | <code>"xtTIE2Ppob"</code> | ASCII5 | <code>"^GHJINEDUAXM&#95;B"</code> | <code>1011</code> | 4 | 3/3 | no |
| 25001682 | BCH_3 | <code>"xtKj2z63PD"</code> | ASCII7 | <code>"jlKj&#92;"zv#Pd"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25001757 | BCH_3 | <code>"xAKJogfqVy"</code> | ASCII5 | <code>"^ECE&#93;KOY^MX&#91;&#95;Y"</code> | <code>0011</code> | 6 | 2/3 | yes |
| 25001782 | BCH_3 | <code>"xbc3jJtkgW"</code> | ASCII7 | <code>"x&#92;u0006C;&#42;J&#124;+o&#92;u0017"</code> | <code>1011</code> | 10 | 3/3 | no |
| 25001930 | BCH_3 | <code>"xs9cRVlGmI"</code> | ASCII7 | <code>"Xs9cpVLG&#92;rH"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25002328 | BCH_3 | <code>"xBfzScIFYa"</code> | ASCII7 | <code>"xBf&#124;RKHfY&#96;"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25002859 | BCH_3 | <code>"xvElHLscsi"</code> | ASCII7 | <code>"(l-H&#92;u0011Hr'yH"</code> | <code>1011</code> | 28 | 2/3 | no |
| 25003070 | BCH_3 | <code>"xeLwklRMd1"</code> | ASCII7 | <code>"h/&#92;u0004gI&#92;&#92;r.&#96;q"</code> | <code>0111</code> | 21 | 3/3 | no |
| 25003254 | BCH_3 | <code>"xdcmrEzO4i"</code> | ASCII5 | <code>"MO&#91;SU&#93;RANDFVSI"</code> | <code>0011</code> | 18 | 3/3 | no |
| 25003492 | BCH_3 | <code>"xI3lCYeEIk"</code> | ASCII7 | <code>"PK3lcY%eIi"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25003560 | BCH_3 | <code>"xic4qYS9pT"</code> | ASCII7 | <code>"xic6q&#92;u0018&#91;1&#96;U"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25003672 | BCH_3 | <code>"xTJeM59RB4"</code> | ASCII7 | <code>"xTKU&#92;ru1RC4"</code> | <code>1011</code> | 6 | 3/3 | no |
| 25003802 | BCH_3 | <code>"xT7gfTeESd"</code> | ASCII7 | <code>"yT3cNTeD^-"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25003852 | BCH_3 | <code>"xiF9CaNXQV"</code> | ASCII7 | <code>"zi&#92;u00069GaNXPv"</code> | <code>1011</code> | 5 | 3/3 | no |
| 25004500 | BCH_3 | <code>"xCfzmhXSol"</code> | ASCII7 | <code>"iCfzl&#96;HSol"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25004510 | BCH_3 | <code>"xIyXB8udF1"</code> | ASCII7 | <code>"lYy&#92;u0004B8ydF!"</code> | <code>0111</code> | 11 | 3/3 | no |
| 25004660 | BCH_3 | <code>"xmpBTu0arY"</code> | ASCII7 | <code>"xm&#96;BVu5ApY"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004706 | BCH_3 | <code>"xQ4Fmgy8yi"</code> | ASCII7 | <code>"XA4Fdgy0}="</code> | <code>0011</code> | 9 | 3/3 | no |
| 25005130 | BCH_3 | <code>"xL3ErOXzFY"</code> | ASCII7 | <code>"yD3arLSzN"</code> | <code>0010</code> | 14 | 4/4 | no |
| 25005180 | BCH_3 | <code>"xvrqsz2kmJ"</code> | ASCII7 | <code>"xfrq3Zv+mJ"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25005222 | BCH_3 | <code>"xgdWeqxAKt"</code> | ASCII7 | <code>"yF&#96;ceQxaK&#36;"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25005418 | BCH_3 | <code>"xv6J4VkBDd"</code> | ASCII7 | <code>"xwvZ5^o&#92;u0002&#92;&#92;d"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25005496 | BCH_3 | <code>"xFOpkijLkV"</code> | ASCII7 | <code>"xF&#95;pj}jLkw"</code> | <code>1011</code> | 4 | 3/3 | no |
| 25005618 | BCH_3 | <code>"xs2cHQbPXX"</code> | ASCII7 | <code>"xr2qHX&#42;PXx"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25005916 | BCH_3 | <code>"xG4MavDdtw"</code> | ASCII7 | <code>"hW&#92;u0014E&#96;vDdtv"</code> | <code>1011</code> | 7 | 3/3 | no |
| 25005957 | BCH_3 | <code>"xHmkPF504p"</code> | ASCII7 | <code>"XHekpF5 4p"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25006008 | BCH_3 | <code>"xaYePSuWKM"</code> | ASCII7 | <code>"x1YeQGywKM"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25006037 | BCH_3 | <code>"xlJD4gjNaG"</code> | ASCII7 | <code>"8dJD&#92;u0015gjNaE"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25006297 | BCH_3 | <code>"xuszuTgTCO"</code> | ASCII7 | <code>"zusz7vcTBO"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25006354 | BCH_3 | <code>"xIxBAYpfrN"</code> | ASCII7 | <code>"HIXF@XpfrF"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25006631 | BCH_3 | <code>"xdTkrNT0Sh"</code> | ASCII7 | <code>")-skuNa&#92;u0012&#92;n0"</code> | <code>0011</code> | 29 | 3/3 | no |
| 25006909 | BCH_3 | <code>"xYg1W1LilK"</code> | ASCII7 | <code>"yYg1W0LlD&#95;"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25007433 | BCH_3 | <code>"xeMnSwioqj"</code> | ASCII7 | <code>"ygM~SRyoqJ"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25007650 | BCH_3 | <code>"xmSEPMSnLt"</code> | ASCII7 | <code>"x&#124;SDRMS.&#92;u001ct"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25007944 | BCH_3 | <code>"xl6p3oBOk9"</code> | ASCII7 | <code>"xl&#92;u0016p7oBkz-"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25008241 | BCH_3 | <code>"xBdbsoOWL2"</code> | ASCII7 | <code>"XCdb3oOSL#"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25008402 | BCH_3 | <code>"xaNGmfCCq4"</code> | ASCII7 | <code>"zaiGLg&#91;C05"</code> | <code>1011</code> | 12 | 3/3 | no |
| 25008618 | BCH_3 | <code>"xp0VkKAXlG"</code> | ASCII7 | <code>"{p 6kKA&#92;u0018lG"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25008638 | BCH_3 | <code>"xoBTeXMlVj"</code> | ASCII7 | <code>"hnB&#92;u0014eXll&#92;u0016j"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25008738 | BCH_3 | <code>"xtSijXJFy5"</code> | ASCII7 | <code>"ptSIjCJfye"</code> | <code>1011</code> | 9 | 3/3 | no |
| 25008956 | BCH_3 | <code>"xRJAZ5q45X"</code> | ASCII7 | <code>"xRJCZ1q&#36;%&#92;u0018"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25009065 | BCH_3 | <code>"xCjkTA3k6o"</code> | ASCII7 | <code>"8Rzk&#92;u0014A3+6o"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25009085 | BCH_3 | <code>"xYRjB4r2tX"</code> | ASCII7 | <code>"xYRbB4R&#92;u001at&#92;u0018"</code> | <code>0111</code> | 6 | 3/3 | no |
| 25009360 | BCH_3 | <code>"x3uyGW4oaR"</code> | ASCII7 | <code>"x3u{Gw4o#R"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25009533 | BCH_3 | <code>"xeoJxfSTrv"</code> | ASCII7 | <code>"peoJy&amp;ST;w"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25009768 | BCH_3 | <code>"xyGCcKeK18"</code> | ASCII7 | <code>"&#124;yGCcoeS38"</code> | <code>0011</code> | 6 | 3/3 | no |

## JPEG 15

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25005966 | BCH_SUPER | <code>"xoqYk"</code> | ASCII7 | <code>"o&#92;u0019s&#93;&amp;m0@Q"</code> | <code>0110</code> | 38 | 4/4 | no |
| 25003294 | BCH_5 | <code>"xk3twixX"</code> | ASCII7 | <code>"8k&#92;u001147ir&#92;u0018ja"</code> | <code>1011</code> | 16 | 3/3 | no |
| 25003422 | BCH_5 | <code>"xqq3fJuL"</code> | ASCII7 | <code>"y&#92;u0011&#92;u000e&#92;u0003!Zaf&#95;O"</code> | <code>1011</code> | 36 | 3/3 | no |
| 25004272 | BCH_5 | <code>"xJMFlRTr"</code> | ASCII7 | <code>"X&#92;u000bO&amp;HBVp"</code> | <code>0001</code> | 9 | 5/5 | no |
| 25005446 | BCH_5 | <code>"xAZxSbQG"</code> | ASCII7 | <code>"lIZhwc;B"</code> | <code>0101</code> | 18 | 5/5 | no |
| 25000206 | BCH_4 | <code>"x2H7IApna"</code> | UInt64 | <code>"12739231097724365517"</code> | <code>0010</code> | 16 | 4/4 | no |
| 25000825 | BCH_4 | <code>"xCpnQXEHF"</code> | ASCII7 | <code>"lI0N&#92;u0010hEhD"</code> | <code>1010</code> | 10 | 4/4 | no |
| 25002240 | BCH_4 | <code>"xM7WmElVc"</code> | UInt64 | <code>"17525100704789878471"</code> | <code>1010</code> | 11 | 4/4 | no |
| 25003853 | BCH_4 | <code>"xG3BZ4D6Y"</code> | ASCII7 | <code>"x&#92;u0007&#92;u0011~Z&lt;E6&#92;u0011&#92;u0016"</code> | <code>1011</code> | 17 | 3/3 | no |
| 25004136 | BCH_4 | <code>"xfR4ZLc61"</code> | ASCII7 | <code>"hnV4zLcvq"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25005689 | BCH_4 | <code>"xghVensyX"</code> | ASCII7 | <code>"&#124;k(WofzyJ"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25005905 | BCH_4 | <code>"xMVxw1bJG"</code> | ASCII7 | <code>"xO&#92;u0017zG0fJG"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25006591 | BCH_4 | <code>"xGDoJk4Z8"</code> | ASCII5 | <code>"NBOVMUBZIHW@UD"</code> | <code>1111</code> | 37 | 3/3 | no |
| 25006622 | BCH_4 | <code>"xqHwcCfMN"</code> | ASCII5 | <code>"VMNYNUCV&#92;&#92;KLHRM"</code> | <code>1011</code> | 36 | 3/3 | no |
| 25008566 | BCH_4 | <code>"xCUFgKnbC"</code> | ASCII7 | <code>"x&#92;u000bU&#92;u0016FKJFJ"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25008633 | BCH_4 | <code>"xkFXSkvKl"</code> | ASCII7 | <code>"}jfxSot{&#124;"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25009789 | BCH_4 | <code>"xPMDp0b3u"</code> | ASCII7 | <code>"&#92;u0018POL1&#92;u0010C&#92;u0011&#93;"</code> | <code>0010</code> | 17 | 4/4 | no |
| 25000138 | BCH_3 | <code>"xjCe4ad8Jj"</code> | ASCII7 | <code>"xBH&#92;u007f5a&#36;&#92;bJn"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25000196 | BCH_3 | <code>"xHWZrB4mZq"</code> | ASCII7 | <code>"{HV&#91;rB4mZu"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25000232 | BCH_3 | <code>"xXOiy9VStj"</code> | ASCII7 | <code>"xLMiy(VWtj"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25000764 | BCH_3 | <code>"xBKPygMqQT"</code> | ASCII7 | <code>"y@Sp}GMqQT"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25001093 | BCH_3 | <code>"xMIns8haJU"</code> | ASCII7 | <code>"&lt;mInS:haX&#92;u0017"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25001533 | BCH_3 | <code>"x2HO7yjtzT"</code> | ASCII7 | <code>"x2IG&#92;u0002)jtYT"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25001665 | BCH_3 | <code>"xQfjrciuV2"</code> | ASCII7 | <code>"qQfjp;qwV2"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25001969 | BCH_3 | <code>"xqkGT5G5Yp"</code> | ASCII7 | <code>"YyjKt5G1&#92;u001dp"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25001989 | BCH_3 | <code>"xnK7HWa1Qz"</code> | ASCII7 | <code>"xnK?HWqQQR"</code> | <code>1011</code> | 6 | 3/3 | no |
| 25002085 | BCH_3 | <code>"xLBjMXfA7v"</code> | ASCII7 | <code>"xMBnE@fi7r"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25002446 | BCH_3 | <code>"xBz0sUFBMF"</code> | ASCII7 | <code>"lF:qsE&#92;u000f&#92;"ES"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25002504 | BCH_3 | <code>"xiJuqC1ZQu"</code> | ASCII7 | <code>"qiN13C1J&#92;u0011u"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25002544 | BCH_3 | <code>"xIsgqUeXiM"</code> | ASCII5 | <code>"^LSY&#92;&#92;&#93;QUNKHGFI"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25002761 | BCH_3 | <code>"xs1DXunGYQ"</code> | ASCII7 | <code>"Xs1N&#124;ulO&#92;u0019Q"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25002768 | BCH_3 | <code>"xDji4pEGc0"</code> | ASCII7 | <code>"&#96;D~i4&#92;u0010ECcp"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25003354 | BCH_3 | <code>"xVRgZIU4zX"</code> | ASCII7 | <code>"XPH&#92;&#92;ry&amp;2zH"</code> | <code>0111</code> | 29 | 3/3 | no |
| 25003465 | BCH_3 | <code>"xAPvVxwqlg"</code> | ASCII7 | <code>"x&#92;tPr^&#124;&#92;u007fq&#96;&amp;"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25003492 | BCH_3 | <code>"xI3lCYeEIk"</code> | ASCII7 | <code>"qI1mCYmEKi"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25003644 | BCH_3 | <code>"xxiArrtZlI"</code> | ASCII7 | <code>"qziQrBtVtH"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25003812 | BCH_3 | <code>"xifvzbQF74"</code> | ASCII7 | <code>"X)f2vCQn74"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25004401 | BCH_3 | <code>"xVjfECLBE3"</code> | ASCII7 | <code>"xvj~ECL&#92;u0012E&#92;u0017"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25005036 | BCH_3 | <code>"xrI1hNYkcj"</code> | ASCII7 | <code>"xrI1hN&#93;Ock"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25005196 | BCH_3 | <code>"xQ8WCruXYJ"</code> | ASCII7 | <code>"xP&#92;&#92;WfzUXIF"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25005381 | BCH_3 | <code>"xVKzAOHK8n"</code> | ASCII7 | <code>"h&#92;u001eKzAKJ&#91;8n"</code> | <code>0111</code> | 6 | 3/3 | no |
| 25006024 | BCH_3 | <code>"xXuA7lK0sy"</code> | ASCII7 | <code>"x&#92;&#92;}&#92;u0001&#92;u0013lO&#92;u0010si"</code> | <code>0111</code> | 8 | 3/3 | no |
| 25006216 | BCH_3 | <code>"xIhjhDMow6"</code> | ASCII7 | <code>"iAk&#42;hDMot4"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25006404 | BCH_3 | <code>"x5fiwdHAbN"</code> | ASCII7 | <code>"h?Fiwd@&#92;u0005bN"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006496 | BCH_3 | <code>"xp9y9sCi2P"</code> | ASCII7 | <code>"jx999sCa&#92;u0010p"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25007094 | BCH_3 | <code>"xAp0tuB45o"</code> | ASCII7 | <code>"&#96;c&#92;u00108TwC45/"</code> | <code>0111</code> | 11 | 3/3 | no |
| 25007392 | BCH_3 | <code>"xrrJ4VL7hb"</code> | ASCII7 | <code>"x{zH4VDghb"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25007705 | BCH_3 | <code>"xfaBh3f4SR"</code> | ASCII7 | <code>"xl#bh&#42;f4CR"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25007836 | BCH_3 | <code>"xJVJtdBEzv"</code> | ASCII7 | <code>"ljTFtdBE~v"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25008803 | BCH_3 | <code>"xT5Dx7y78V"</code> | ASCII6 | <code>"^4(&#92;&#92;#Q1V&#95;^Q"</code> | <code>0011</code> | 30 | 3/3 | no |
| 25009104 | BCH_3 | <code>"xMGPh9y3so"</code> | ASCII7 | <code>"X&#92;u001dO&#92;u0010H9&#92;u00193&#95;o"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25009489 | BCH_3 | <code>"xNk7KnMEX2"</code> | ASCII7 | <code>"{Nk7O~MAz2"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25009676 | BCH_3 | <code>"xCBx1PpPiA"</code> | ASCII7 | <code>"xGBzqXp&#92;u0011iC"</code> | <code>1011</code> | 5 | 3/3 | no |
| 25009801 | BCH_3 | <code>"xtT8zguYPd"</code> | ASCII7 | <code>"xdT&lt;zwuX&#92;u0010d"</code> | <code>1011</code> | 4 | 3/3 | no |
| 25009917 | BCH_3 | <code>"xrBu82aBXL"</code> | ASCII7 | <code>"~wZW00M&#92;u0002&#92;&#92;I"</code> | <code>0011</code> | 20 | 3/3 | no |
| 25009929 | BCH_3 | <code>"xXrW3DPk68"</code> | ASCII7 | <code>"z&#92;&#92;r&#92;u0017#DT+68"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25010069 | BCH_3 | <code>"xf4Wk2Ym3q"</code> | ASCII7 | <code>"ho4&#92;u0017+2Im&#92;u001by"</code> | <code>0011</code> | 9 | 3/3 | no |

## JPEG 10

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001785 | BCH_5 | <code>"xZjijnh1"</code> | ASCII7 | <code>"qJjy&#96;mi&#92;u007fU&#92;u0007"</code> | <code>0111</code> | 18 | 2/3 | no |
| 25004339 | BCH_5 | <code>"xJzO0u4W"</code> | ASCII5 | <code>"RPYRIATG&#95;HTTBN"</code> | <code>0011</code> | 40 | 3/3 | no |
| 25000068 | BCH_4 | <code>"xABZ8ArzA"</code> | ASCII7 | <code>"3f&amp;Z&#92;&#92;&#92;u000f&#92;u007f&#92;u001bO"</code> | <code>1010</code> | 38 | 4/4 | no |
| 25001634 | BCH_4 | <code>"xPupNM7Ex"</code> | UInt64 | <code>"17321280697801360337"</code> | <code>0010</code> | 19 | 4/4 | no |
| 25001776 | BCH_4 | <code>"xsGoUT19y"</code> | ASCII7 | <code>"&gt;bFi&#92;u0015V59y"</code> | <code>0110</code> | 13 | 4/4 | no |
| 25001824 | BCH_4 | <code>"xDpL8GkOy"</code> | ASCII7 | <code>"xL&#96;L(&#92;u0001K&#92;u001bI"</code> | <code>0010</code> | 12 | 4/4 | no |
| 25004333 | BCH_4 | <code>"xkZEmkUud"</code> | ASCII7 | <code>"X+&#96;U&#93;+&#92;u001b&#92;u0007g"</code> | <code>0010</code> | 27 | 4/4 | no |
| 25004911 | BCH_4 | <code>"xiizUPsvk"</code> | ASCII7 | <code>"#)X&#95;#W~f#,"</code> | <code>0111</code> | 40 | 2/3 | no |
| 25008240 | BCH_4 | <code>"x54Pd2D7r"</code> | ASCII7 | <code>"&#92;u001854E~&#92;u0012F?r"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25008808 | BCH_4 | <code>"xpjfh9JOR"</code> | ASCII7 | <code>"~xjo(9^OV"</code> | <code>0010</code> | 8 | 3/4 | yes |
| 25009520 | BCH_4 | <code>"xSrCRuDR8"</code> | ASCII7 | <code>"HVsBBu&#92;u0000R&#92;b"</code> | <code>1010</code> | 12 | 4/4 | no |
| 25000236 | BCH_3 | <code>"x6889HwTQZ"</code> | ASCII7 | <code>"xv&#92;u001c28&#92;bw&#92;&#92;Us"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25000300 | BCH_3 | <code>"xh66FkAs2c"</code> | ASCII5 | <code>"NTP&#95;FZDR&#92;&#92;CYTKF"</code> | <code>0111</code> | 12 | 3/3 | no |
| 25001549 | BCH_3 | <code>"xcLjMWwJhX"</code> | ASCII7 | <code>"&#124;cDZAWwOh&#92;u000b"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25001897 | BCH_3 | <code>"x5Sn9BAhxB"</code> | ASCII7 | <code>"x5{M9BAhyZ"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25003309 | BCH_3 | <code>"xTeX8pKoz9"</code> | ASCII7 | <code>"xTeD8&#96;K#;9"</code> | <code>1011</code> | 14 | 3/3 | no |
| 25003874 | BCH_3 | <code>"x8uZinvzQT"</code> | ASCII7 | <code>"h&#124;qzafRiYv"</code> | <code>0011</code> | 25 | 3/3 | no |
| 25004078 | BCH_3 | <code>"x0CAMDUXHu"</code> | ASCII7 | <code>"y&#92;u0010DAHEuzIu"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25004509 | BCH_3 | <code>"x2nc4jfZMm"</code> | ASCII7 | <code>"&#96;2f#0&#42;frD}"</code> | <code>1011</code> | 13 | 3/3 | no |
| 25004650 | BCH_3 | <code>"xaiSLedO7x"</code> | ASCII7 | <code>"x!i&#92;u001bdelO;&gt;"</code> | <code>0111</code> | 13 | 3/3 | no |
| 25004710 | BCH_3 | <code>"xpjY8tYKQp"</code> | ASCII7 | <code>"L6FMiT&#92;u0012 Wy"</code> | <code>1011</code> | 41 | 3/3 | no |
| 25005825 | BCH_3 | <code>"xT3CwEZ56i"</code> | ASCII7 | <code>"&lt;Tc'w&#93;&gt;4f&#91;"</code> | <code>1011</code> | 22 | 3/3 | no |
| 25006560 | BCH_3 | <code>"xRDTiIRGO1"</code> | ASCII5 | <code>"^UQSVZKZICRS&#95;P"</code> | <code>1011</code> | 24 | 3/3 | no |
| 25006574 | BCH_3 | <code>"xsawAmIxQ6"</code> | ASCII7 | <code>"&#124;W VU5A5P4"</code> | <code>0011</code> | 26 | 3/3 | no |
| 25008474 | BCH_3 | <code>"xbspxJVU92"</code> | ASCII7 | <code>"yb70tJVT&#92;u001bp"</code> | <code>0111</code> | 13 | 3/3 | no |
| 25009628 | BCH_3 | <code>"xGz0vP5TcB"</code> | ASCII7 | <code>"lO{qtC#&#92;u0010cB"</code> | <code>0011</code> | 15 | 3/3 | no |
| 25009756 | BCH_3 | <code>"xZPsMoyTaW"</code> | ASCII7 | <code>"p&#92;u001a&#93;;&#93;n/WGQ"</code> | <code>0011</code> | 27 | 3/3 | no |
| 25009996 | BCH_3 | <code>"xpG4pLXcaF"</code> | ASCII7 | <code>"xpn&lt;hLyoAF"</code> | <code>0011</code> | 10 | 3/3 | no |

## JPEG 5

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25002005 | BCH_SUPER | <code>"xtqt7"</code> | ASCII5 | <code>"WKF@ZMULWJ&#93;MSV"</code> | <code>1111</code> | 46 | 3/3 | no |
| 25002113 | BCH_SUPER | <code>"xd8Kq"</code> | ASCII7 | <code>"i&#92;u0004%FQ&#93;&#92;u007f&#92;u0012SR"</code> | <code>1011</code> | 39 | 3/3 | no |
| 25002474 | BCH_SUPER | <code>"xgcEt"</code> | ASCII7 | <code>"P&#36;)H;i&#92;u0007L&#92;u0018G"</code> | <code>1111</code> | 53 | 3/3 | no |
| 25003046 | BCH_SUPER | <code>"xaPnP"</code> | ASCII7 | <code>"N&#92;&#92;~cT gO&#93;"</code> | <code>1010</code> | 50 | 4/4 | no |
| 25000593 | BCH_5 | <code>"xmuw8sWp"</code> | ASCII5 | <code>"FPJCNVXWWQIXVE"</code> | <code>0111</code> | 48 | 3/3 | no |
| 25001861 | BCH_5 | <code>"xtWz5jq1"</code> | ASCII7 | <code>"9&#92;u0006a&#36;urq&#92;rWE"</code> | <code>1111</code> | 36 | 3/3 | no |
| 25001907 | BCH_5 | <code>"xiBOVVQB"</code> | ASCII7 | <code>"-&lt;;,&#92;u001f&#96;K:B"</code> | <code>1010</code> | 51 | 4/4 | no |
| 25000612 | BCH_4 | <code>"xyfLtiJH7"</code> | ASCII7 | <code>"yJjH&#92;u0011E&#42;)G&#92;u0010"</code> | <code>0111</code> | 33 | 3/3 | no |
| 25001800 | BCH_4 | <code>"xtJLpQkKs"</code> | UInt64 | <code>"15380986445265715192"</code> | <code>0010</code> | 40 | 4/4 | no |
| 25009388 | BCH_4 | <code>"xNDMoEX6E"</code> | UInt64 | <code>"3524107775608989005"</code> | <code>0010</code> | 26 | 4/4 | no |
| 25000369 | BCH_3 | <code>"xKvCWM6uPK"</code> | UInt64 | <code>"15527753123618219098"</code> | <code>1010</code> | 49 | 4/4 | no |
| 25001764 | BCH_3 | <code>"xgWpune2Qt"</code> | ASCII7 | <code>"yWy4=m?MkU"</code> | <code>0111</code> | 38 | 3/3 | no |
| 25004717 | BCH_3 | <code>"xwrzwdeYk4"</code> | ASCII7 | <code>"&#92;u007fVfv6gd&#92;u0015i&amp;"</code> | <code>1111</code> | 24 | 2/3 | no |
| 25004777 | BCH_3 | <code>"xXKfezJOj9"</code> | ASCII7 | <code>"y&#92;&#92;Pb-&#92;u001ci&#92;u000fJ"</code> | <code>1010</code> | 28 | 4/4 | no |
| 25006339 | BCH_3 | <code>"xxuBS3izhY"</code> | UInt64 | <code>"863738549519380361"</code> | <code>0110</code> | 44 | 4/4 | no |
| 25006650 | BCH_3 | <code>"xbjv7sVgHy"</code> | ASCII7 | <code>";q&#92;"x&#92;baWTFm"</code> | <code>0111</code> | 36 | 3/3 | no |
