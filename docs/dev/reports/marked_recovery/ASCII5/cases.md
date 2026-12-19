# ASCII5 wrong IDs

[Type report](README.md) | [Case data](wrong.csv)

Expected and recovered values are JSON strings. Errors compare the original 96 protected positions with the model decisions. Distance compares those decisions with the recovered codeword. A retained row passes both proposed checks. The version field contains all four raw bits.

## PNG

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25008051 | BCH_5 | <code>"NCHRRGVBUBD"</code> | ASCII7 | <code>"~p%&#92;u0015k&#92;u0001UK&#92;tD"</code> | <code>0011</code> | 23 | 3/3 | no |
| 25004211 | BCH_4 | <code>"YLOMRFPPPHTC"</code> | ASCII5 | <code>"&#92;&#92;&#92;&#92;MMRVTPXL&#92;&#92;R"</code> | <code>0010</code> | 16 | 4/4 | no |
| 25009743 | BCH_4 | <code>"EEIMCGQFQDKB"</code> | ASCII5 | <code>"DEI^CG@FYLJR"</code> | <code>1010</code> | 8 | 4/4 | no |
| 25000791 | BCH_3 | <code>"QJILQQCYXZRGWT"</code> | ASCII5 | <code>"PJILYTCITZQWUT"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25001027 | BCH_3 | <code>"FQPKPGOBDXJXXH"</code> | ASCII5 | <code>"FXXGPGLRDHJ&#92;&#92;XH"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25001575 | BCH_3 | <code>"CVOBGAFTXSSCWQ"</code> | ASCII5 | <code>"SROPOKNUYKS&#91;VW"</code> | <code>0011</code> | 20 | 3/3 | no |
| 25003579 | BCH_3 | <code>"BIRPEYHGGFEMPP"</code> | ASCII5 | <code>"BYRPUYZGVCUYXX"</code> | <code>0111</code> | 14 | 3/3 | no |
| 25004307 | BCH_3 | <code>"UJVOLTUMUPWVBK"</code> | ASCII5 | <code>"IJVCDTUEUPWWRK"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25005495 | BCH_3 | <code>"BEPNTHYTWHIZOJ"</code> | ASCII5 | <code>"BUJGDLYTWHH^GJ"</code> | <code>0011</code> | 12 | 2/3 | yes |
| 25005855 | BCH_3 | <code>"DGBELKBLLJHYAQ"</code> | ASCII5 | <code>"DFCMNIJHDJCYAS"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25005931 | BCH_3 | <code>"GRRWGYXWLTRTSY"</code> | ASCII7 | <code>"&#92;u001d&#92;u0001.&gt;&lt;&#92;u001aH%dy"</code> | <code>0011</code> | 16 | 3/3 | no |
| 25006159 | BCH_3 | <code>"WCBXISWPRHEBGC"</code> | ASCII5 | <code>"WCJMOEOPZH^NEG"</code> | <code>0011</code> | 24 | 3/3 | no |
| 25007019 | BCH_3 | <code>"QNZMNNUMGKAFUF"</code> | ASCII5 | <code>"YF^MNNUIGKECEE"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25009307 | BCH_3 | <code>"GGKIQPVRCITDHQ"</code> | ASCII5 | <code>"GJ@Y@QSVKMTLXU"</code> | <code>0011</code> | 19 | 3/3 | no |

## JPEG 75

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000111 | BCH_4 | <code>"WFADLKKUARRM"</code> | ASCII5 | <code>"VVENN&#91;CTARBH"</code> | <code>1010</code> | 16 | 4/4 | no |
| 25003071 | BCH_4 | <code>"JGKDZUQVPXAL"</code> | ASCII5 | <code>"JCGAKUQVPHSY"</code> | <code>0010</code> | 19 | 4/4 | no |
| 25006899 | BCH_4 | <code>"VKVQYRSGXSUA"</code> | UInt64 | <code>"17576809281536510484"</code> | <code>1010</code> | 9 | 4/4 | no |
| 25008639 | BCH_4 | <code>"GTKIONRHYHIM"</code> | ASCII5 | <code>"OP&#95;BNNBHYJII"</code> | <code>0010</code> | 16 | 4/4 | no |
| 25000203 | BCH_3 | <code>"RMWHUQXZNKHEZM"</code> | ASCII5 | <code>"RIVH&#92;&#92;&#95;T^NHI&#93;^M"</code> | <code>0011</code> | 16 | 3/3 | no |
| 25000551 | BCH_3 | <code>"IDCKQZSCLCHTEU"</code> | ASCII5 | <code>"&#93;@IITRSKMRHLEU"</code> | <code>0011</code> | 20 | 3/3 | no |
| 25001567 | BCH_3 | <code>"LPHVEUOXYXFNIJ"</code> | ASCII5 | <code>"LTIUET&#91;T&#92;&#92;&#92;&#92;&#92;&#92;IPL"</code> | <code>1011</code> | 31 | 3/3 | no |
| 25001687 | BCH_3 | <code>"XEQJJSRWWOWXTN"</code> | ASCII5 | <code>"^@XHIZZ&#91;^&#93;AHPN"</code> | <code>0111</code> | 30 | 3/3 | no |
| 25002291 | BCH_3 | <code>"FDFTUPPEZCUEAC"</code> | ASCII5 | <code>"D&#93;DTQPTU^C&#91;LEK"</code> | <code>0011</code> | 18 | 3/3 | no |
| 25004847 | BCH_3 | <code>"XVUDVGIKWOVUBP"</code> | ASCII5 | <code>"HFIDGOHCW&#91;RGWL"</code> | <code>0011</code> | 25 | 3/3 | no |
| 25005439 | BCH_3 | <code>"KZHWUVIGBKVQIG"</code> | ASCII5 | <code>"OZH&#95;TAIGBSXQHK"</code> | <code>0011</code> | 16 | 3/3 | no |
| 25005495 | BCH_3 | <code>"BEPNTHYTWHIZOJ"</code> | ASCII5 | <code>"BUHEDHYTWHH&#91;GN"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25006107 | BCH_3 | <code>"DQCJXRAMBNCNPX"</code> | ASCII5 | <code>"LUSNRVAMBJANP&#92;&#92;"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25009091 | BCH_3 | <code>"CQQDMMEFJZOYHO"</code> | ASCII5 | <code>"&#91;PHFM&#93;MNXOKHH&#95;"</code> | <code>1011</code> | 21 | 3/3 | no |
| 25009283 | BCH_3 | <code>"ASNJHMQQCRZFJZ"</code> | ASCII5 | <code>"BKNITEVQSCRFJ&#91;"</code> | <code>0011</code> | 22 | 3/3 | no |
| 25009647 | BCH_3 | <code>"EHJNXJJPIXBQHQ"</code> | ASCII5 | <code>"DHTNZ@RIK&#92;&#92;BCLU"</code> | <code>0111</code> | 25 | 3/3 | no |

## JPEG 50

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25002603 | BCH_5 | <code>"XZUDGRXNDRH"</code> | ASCII5 | <code>"&#95;T&#93;DURVSGYM&#95;BX"</code> | <code>1011</code> | 30 | 3/3 | no |
| 25004935 | BCH_5 | <code>"UCLGQOEAVAN"</code> | ASCII5 | <code>"QQHGRAUQYBVCZX"</code> | <code>0011</code> | 29 | 3/3 | no |
| 25002243 | BCH_4 | <code>"RDWAHIJQYHMP"</code> | ASCII5 | <code>"W@QULBJPMILQ"</code> | <code>1010</code> | 20 | 4/4 | no |
| 25005111 | BCH_4 | <code>"CMXAMGOLZOVV"</code> | UInt64 | <code>"2258008469944648811"</code> | <code>1010</code> | 24 | 4/4 | no |
| 25009067 | BCH_4 | <code>"YUAHVCTDMQZQ"</code> | ASCII5 | <code>"XUEDLGFL&#93;S^V"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25000691 | BCH_3 | <code>"DYYQGBPDVCOZUD"</code> | ASCII5 | <code>"DYYQWFW&#92;&#92;TBKH&#92;&#92;G"</code> | <code>0111</code> | 24 | 3/3 | no |
| 25002579 | BCH_3 | <code>"NRDMWXLAGKOCEV"</code> | ASCII5 | <code>"&#92;&#92;BJMWX@WABO@L&#95;"</code> | <code>0011</code> | 23 | 3/3 | no |
| 25002815 | BCH_3 | <code>"IEHLBSDNOJCJRH"</code> | ASCII5 | <code>"@DIOBWLN&#95;HRJRZ"</code> | <code>0011</code> | 18 | 3/3 | no |
| 25003171 | BCH_3 | <code>"OPCMTZNZNXAMDG"</code> | ASCII7 | <code>"9O(6rIS&#92;u001bM&#92;u001a"</code> | <code>1011</code> | 45 | 3/3 | no |
| 25003307 | BCH_3 | <code>"ELRPEYYCCOZUAU"</code> | ASCII5 | <code>"K&#92;&#92;R&#92;&#92;EIQZAGZW@&#92;&#92;"</code> | <code>0011</code> | 19 | 2/3 | yes |
| 25003898 | BCH_3 | <code>"ERIAFYDFMBKWGZ"</code> | ASCII5 | <code>"ARIDNYDFMBKVDZ"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004727 | BCH_3 | <code>"CFVPJTEBKACFIC"</code> | ASCII5 | <code>"BDVQJVMAIB@FKO"</code> | <code>0011</code> | 21 | 3/3 | no |
| 25005363 | BCH_3 | <code>"UKYPCNQSTKCOLD"</code> | ASCII5 | <code>"SAOQSSAEEOXKEF"</code> | <code>1111</code> | 35 | 3/3 | no |
| 25006075 | BCH_3 | <code>"LEQAIONLYGEURT"</code> | ASCII5 | <code>"LEUA&#91;LN&#92;&#92;YEAEPB"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25006571 | BCH_3 | <code>"NNVARIEFIIJFRD"</code> | ASCII5 | <code>"NNVSRIEAIIBTPD"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25008139 | BCH_3 | <code>"PKNZHCPNDZDCBH"</code> | ASCII5 | <code>"RJW^PA&#92;&#92;ND^T@BE"</code> | <code>0011</code> | 19 | 3/3 | no |
| 25008339 | BCH_3 | <code>"YBUOQSYJENWIAL"</code> | ASCII5 | <code>"YJUMQS&#93;ZMFTMA&#92;&#92;"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25008934 | BCH_3 | <code>"IOBQKINOFRTYJB"</code> | ASCII5 | <code>"IOFY&#91;INGFZTYZB"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25009043 | BCH_3 | <code>"GZLTTHFJJZLQKS"</code> | ASCII5 | <code>"SJ&#92;&#92;VTHFB&#95;X&#92;&#92;QKQ"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25010051 | BCH_3 | <code>"MVZPILYOGZQHST"</code> | ASCII5 | <code>"LD&#91;TQAYKWRQ@ST"</code> | <code>0011</code> | 11 | 3/3 | no |

## JPEG 30

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000043 | BCH_4 | <code>"AVJZDLVJZDDK"</code> | UInt64 | <code>"866136693245816248"</code> | <code>0010</code> | 17 | 4/4 | no |
| 25000284 | BCH_4 | <code>"WZNAUCHTGZCJ"</code> | ASCII5 | <code>"GZNAUCHTGJCJP&#95;"</code> | <code>0011</code> | 1 | 3/3 | no |
| 25005179 | BCH_4 | <code>"OEDPJPULAAYQ"</code> | ASCII5 | <code>"COBRZQU&#95;JHQXXI"</code> | <code>1111</code> | 29 | 3/3 | no |
| 25005722 | BCH_4 | <code>"IFJIWNMPGPYX"</code> | ASCII5 | <code>"HFJIWXM@WPYH"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25000196 | BCH_3 | <code>"FJOTDHSFVXQTZC"</code> | ASCII5 | <code>"FK&#95;UEHSBVXAUZC"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25001015 | BCH_3 | <code>"CTVNXUGTNSNWRJ"</code> | ASCII7 | <code>".K=E'y&#91;Y&#92;&#92;j"</code> | <code>0111</code> | 16 | 3/3 | no |
| 25001231 | BCH_3 | <code>"JXFBSHFLYYUDAJ"</code> | ASCII5 | <code>"L&#92;&#92;DJQLBDQX&#95;UGJ"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25002598 | BCH_3 | <code>"PPXGHIABFFCQYQ"</code> | ASCII5 | <code>"PPYGXIABODSQYQ"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25003126 | BCH_3 | <code>"UVTSSWHHLNBOWX"</code> | ASCII5 | <code>"S^VWCW@HLEF&#95;SX"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25003730 | BCH_3 | <code>"UDETZFXLZZTZKU"</code> | ASCII5 | <code>"QDETZW^EZZTZKU"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004078 | BCH_3 | <code>"YMCCKTWTHZXOMU"</code> | ASCII5 | <code>"YMCBKTWTHZX&#95;OU"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25004958 | BCH_3 | <code>"JDVPBWZCBBVXNE"</code> | ASCII5 | <code>"JDRPJSZG@BVXNE"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25005134 | BCH_3 | <code>"DQIXRBQXGQEFUQ"</code> | ASCII5 | <code>"TSIHPJQHGAEFUQ"</code> | <code>1011</code> | 7 | 3/3 | no |
| 25005359 | BCH_3 | <code>"FHSFSIXUMTCOUK"</code> | ASCII5 | <code>"KRQEKY&#95;PKDSY^I"</code> | <code>1011</code> | 35 | 3/3 | no |
| 25005378 | BCH_3 | <code>"XVYWOOYATIUKNZ"</code> | ASCII5 | <code>"PRXWOOQCTPUKKZ"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25005438 | BCH_3 | <code>"JDCNOEXBLLRMDW"</code> | ASCII5 | <code>"ZDCNOEXBLLROUC"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25005827 | BCH_3 | <code>"IUPJYZZXFLQUWQ"</code> | ASCII7 | <code>"&#92;u0007XTL&#92;&#92;&#92;&#92;zg)z"</code> | <code>0111</code> | 27 | 3/3 | no |
| 25006107 | BCH_3 | <code>"DQCJXRAMBNCNPX"</code> | ASCII5 | <code>"MTRNPRCMFXCFPX"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25006352 | BCH_3 | <code>"ONQKBINUFBMFKI"</code> | ASCII5 | <code>"MFQKKI^UDBMFKI"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006396 | BCH_3 | <code>"ELTUEBESFJWUBP"</code> | ASCII5 | <code>"ELTTMRESVHWUBP"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006406 | BCH_3 | <code>"YPOROJCNXUVUPV"</code> | ASCII5 | <code>"YPOPNKCN&#92;&#92;WVYPR"</code> | <code>0111</code> | 6 | 3/3 | no |
| 25006921 | BCH_3 | <code>"HIOOHFDFZROWGY"</code> | ASCII5 | <code>"HIOOHDLFZZOWWY"</code> | <code>1011</code> | 4 | 3/3 | no |
| 25006931 | BCH_3 | <code>"JBNKCZMMWLTOQN"</code> | ASCII5 | <code>"NRNIK^DGS^AOSG"</code> | <code>0011</code> | 20 | 3/3 | no |
| 25007112 | BCH_3 | <code>"WLHDIRKVWXFMCL"</code> | ASCII5 | <code>"FLHDIRKVSXFIGH"</code> | <code>1011</code> | 4 | 3/3 | no |
| 25007286 | BCH_3 | <code>"SFHTXQGSCHLRKL"</code> | ASCII5 | <code>"SFH@XCG&#91;CHLRKL"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25007391 | BCH_3 | <code>"OPPKEFXYQTCIFH"</code> | ASCII5 | <code>"VYW&#91;DXN&#93;YPGILH"</code> | <code>1011</code> | 23 | 3/3 | no |
| 25007619 | BCH_3 | <code>"TZDDGTVBYXAOJW"</code> | ASCII5 | <code>"^NFDSVVBYXUGKE"</code> | <code>1011</code> | 13 | 3/3 | no |
| 25007846 | BCH_3 | <code>"HHHZCXZMTFHTPC"</code> | ASCII5 | <code>"HHLPCXZM@NHTRC"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25008044 | BCH_3 | <code>"CMDUWWIWHHZRDH"</code> | ASCII5 | <code>"BMDTWWIWBHJRDK"</code> | <code>1011</code> | 5 | 2/3 | no |
| 25008056 | BCH_3 | <code>"NHPFEOKXBOFOPJ"</code> | ASCII5 | <code>"NHRBEOCXBOFOPG"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25008214 | BCH_3 | <code>"RYLCQQSRHLSITZ"</code> | ASCII5 | <code>"VYJCQQSRH&#92;&#92;SITB"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25008390 | BCH_3 | <code>"PUNBNWYOVWXCYC"</code> | ASCII5 | <code>"TUNBNWYORGXCKB"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25008618 | BCH_3 | <code>"HDVIFGAJESETFH"</code> | ASCII5 | <code>"HDVAFWACECQTFH"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25008884 | BCH_3 | <code>"NKTXPQWTJCDCMC"</code> | ASCII5 | <code>"NKTXQQSTZCECMS"</code> | <code>1011</code> | 5 | 3/3 | no |
| 25009290 | BCH_3 | <code>"CZVNVFNHTVQTNW"</code> | ASCII5 | <code>"CJVNW^NATVQTFW"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25009390 | BCH_3 | <code>"AJQCWKWBDFDLEP"</code> | ASCII5 | <code>"AJQCWKWZDF&#92;&#92;LEP"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25009410 | BCH_3 | <code>"CKMVQYZFOENVFE"</code> | ASCII5 | <code>"SKOVQYXFODNVNE"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25009634 | BCH_3 | <code>"FMBPPQKMZDQCGC"</code> | ASCII5 | <code>"FM@RQQKMRDYKGA"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25010051 | BCH_3 | <code>"MVZPILYOGZQHST"</code> | ASCII5 | <code>"LEZUYNYKE^QZB&#92;&#92;"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25010142 | BCH_3 | <code>"WMWKWKQTQPAIKY"</code> | ASCII5 | <code>"WM^KWJQTSPAIBY"</code> | <code>1011</code> | 4 | 3/3 | no |

## JPEG 20

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000315 | BCH_SUPER | <code>"RPHNCTI"</code> | UInt64 | <code>"14203412941360389346"</code> | <code>0110</code> | 22 | 4/4 | no |
| 25002493 | BCH_5 | <code>"EBZJFJGPGOD"</code> | ASCII5 | <code>"&#93;CRJWHVJWO@"</code> | <code>0001</code> | 18 | 5/5 | no |
| 25002998 | BCH_5 | <code>"GWHKLTCIVHC"</code> | ASCII5 | <code>"WWKTTHWLTJCQOI"</code> | <code>1011</code> | 32 | 3/3 | no |
| 25007139 | BCH_5 | <code>"PEOMITHGPBN"</code> | UInt64 | <code>"585896483134466601"</code> | <code>1110</code> | 52 | 3/4 | no |
| 25007854 | BCH_5 | <code>"YAMFBTROGJC"</code> | ASCII5 | <code>"&#91;QUFBYRNGBC"</code> | <code>0001</code> | 13 | 5/5 | no |
| 25004852 | BCH_4 | <code>"LYVDMJJDUAKY"</code> | ASCII5 | <code>"MYZDOKJD&#93;@KY"</code> | <code>1010</code> | 5 | 4/4 | no |
| 25004932 | BCH_4 | <code>"THYYASHPBDEK"</code> | UInt64 | <code>"2459973439060003516"</code> | <code>0110</code> | 8 | 4/4 | no |
| 25005756 | BCH_4 | <code>"ICZHOYDCVGCQ"</code> | ASCII7 | <code>"&#36;=P~&#36;&#92;u000ecE&#92;f"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25007609 | BCH_4 | <code>"QVEJEAUTHCGD"</code> | ASCII5 | <code>"QVEJMAUTHCMB"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25007902 | BCH_4 | <code>"XEONYEDBEVGX"</code> | UInt64 | <code>"9250363627058239697"</code> | <code>0110</code> | 30 | 4/4 | no |
| 25008440 | BCH_4 | <code>"IQNYYFPGBUZO"</code> | ASCII5 | <code>"IQNIIGPGCEXOY@"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25009275 | BCH_4 | <code>"NSGZLHKWIWAY"</code> | ASCII7 | <code>"6Ced&#92;n&#92;u0011Ow&#92;u0004&#92;u001e"</code> | <code>0111</code> | 37 | 3/3 | no |
| 25000002 | BCH_3 | <code>"VEQGRERXLPMWND"</code> | ASCII5 | <code>"VEQVVFVXN@YVLD"</code> | <code>0011</code> | 16 | 2/3 | yes |
| 25000589 | BCH_3 | <code>"JLMHADGWXMVLSJ"</code> | ASCII5 | <code>"JLOJADEGPEVLQJ"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25000679 | BCH_3 | <code>"KLMOIHRCMPJZYS"</code> | ASCII5 | <code>"MJ&#95;OFBRWI&#91;NK&#92;&#92;C"</code> | <code>0011</code> | 31 | 3/3 | no |
| 25000968 | BCH_3 | <code>"JHZMGTXQGLEEXL"</code> | ASCII5 | <code>"J@ZMETPEGLEGXL"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25000997 | BCH_3 | <code>"RMCGTYDZASIRMI"</code> | ASCII5 | <code>"RMBGT&#92;&#92;DZASMROI"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25001376 | BCH_3 | <code>"SQRQWQPHPODEPD"</code> | ASCII5 | <code>"SQSPWQ@I@ODEPD"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25001588 | BCH_3 | <code>"SSHDKDNSRLEMHG"</code> | ASCII5 | <code>"WS&#92;&#92;BKGNSRHEMHC"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25002018 | BCH_3 | <code>"ZFDSETZJKUIAMS"</code> | ASCII5 | <code>"ZFDCET&#91;JAUHAMW"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25002188 | BCH_3 | <code>"UFDLSDCLNXDAXE"</code> | ASCII5 | <code>"UFLLCDSLN&#92;&#92;UAXA"</code> | <code>0111</code> | 6 | 2/3 | no |
| 25002234 | BCH_3 | <code>"BMZOPTUZREAXYM"</code> | ASCII5 | <code>"JMZNQ&#92;&#92;EZR&#92;&#92;AXIM"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25002346 | BCH_3 | <code>"QCZHCWGKUTLMSC"</code> | ASCII5 | <code>"QIRICAWK&#95;NLOSK"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25002373 | BCH_3 | <code>"TQKFAFWZEVNQPV"</code> | ASCII5 | <code>"TAKFAFWCEVOQ@^"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25002713 | BCH_3 | <code>"IAJKWPOJHXGQKX"</code> | ASCII5 | <code>"KAHKWPOJH^GQKX"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25002978 | BCH_3 | <code>"HWAFDBNGCSYUDS"</code> | ASCII5 | <code>"ZUAVNCNGGKQUTS"</code> | <code>0111</code> | 16 | 3/3 | no |
| 25003256 | BCH_3 | <code>"ENJEKXKCQJKNWF"</code> | ASCII5 | <code>"ENNEK&#92;&#92;KSYBKNWB"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004380 | BCH_3 | <code>"WGCAQIJGWYBQZI"</code> | ASCII5 | <code>"WGCAAINCTYBUPX"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25004621 | BCH_3 | <code>"QJGPOYYGUYFFLD"</code> | ASCII5 | <code>"QJOXOYYGUYFFLV"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25004706 | BCH_3 | <code>"EYJBCHIHUGTPPG"</code> | ASCII5 | <code>"GXJBKHIHWGVTPC"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25004722 | BCH_3 | <code>"DWYMQZBXZODFMD"</code> | ASCII5 | <code>"F&#95;KDYXCYKODWMF"</code> | <code>0011</code> | 18 | 3/3 | no |
| 25005012 | BCH_3 | <code>"IFZYPHAYRLKZTG"</code> | ASCII5 | <code>"HBZXPKAYSLKZVG"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25005124 | BCH_3 | <code>"AIKJQIPJZVZAFW"</code> | ASCII5 | <code>"EHKZYIRHZVJADW"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25005126 | BCH_3 | <code>"WZXUTZNDCSFQUS"</code> | ASCII5 | <code>"CR^&#92;&#92;U&#95;NHBSBPUC"</code> | <code>0011</code> | 18 | 3/3 | no |
| 25005383 | BCH_3 | <code>"IZZPNVVITWDHRR"</code> | ASCII5 | <code>"YJ&#95;&#91;OFTCV^PCXQ"</code> | <code>0011</code> | 26 | 3/3 | no |
| 25005425 | BCH_3 | <code>"BAOXEJIDEBPGPE"</code> | ASCII5 | <code>"BA&#95;XEJY@ERXGPE"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25005510 | BCH_3 | <code>"IQMQIYSUJLGSEA"</code> | ASCII5 | <code>"YQMYIYSEZLTSQI"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25005985 | BCH_3 | <code>"GBAJYPPJAAJILX"</code> | ASCII5 | <code>"EBAB&#93;PPJAKJILP"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006090 | BCH_3 | <code>"SGFYEUGKHZVXCU"</code> | ASCII5 | <code>"SCF&#95;EUGOHZRXC&#93;"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25006394 | BCH_3 | <code>"XLQEZHBQXSTXZH"</code> | ASCII5 | <code>"PLQM&#91;HDAXSDZZM"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25006589 | BCH_3 | <code>"TVZQHEEZJDOBSG"</code> | ASCII5 | <code>"TVZQHEEKJDKBSG"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25006758 | BCH_3 | <code>"AOUUJGUTBMNONM"</code> | ASCII5 | <code>"AGYWLWUTBINKZO"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25006780 | BCH_3 | <code>"MHVYXMXURLVVQG"</code> | ASCII5 | <code>"&#93;HRYXIXURLRVPE"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006904 | BCH_3 | <code>"VTZLEFIGEDFLIF"</code> | ASCII5 | <code>"VPZLEBIGAFFNIF"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006945 | BCH_3 | <code>"OJKUVXIEJRRBMR"</code> | ASCII5 | <code>"&#95;H&#91;WVXYAJRRRMR"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25007292 | BCH_3 | <code>"LERCRJTFVXXAWP"</code> | ASCII5 | <code>"LEBSRFTF^HXE&#95;D"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25007521 | BCH_3 | <code>"IMOBUMDFNIQTLZ"</code> | ASCII5 | <code>"AMOBML@FNIATLZ"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25007741 | BCH_3 | <code>"DTUOJVICUHSEQS"</code> | ASCII5 | <code>"D&#92;&#92;UO@VICUHSEQS"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25007768 | BCH_3 | <code>"MYBVEGMZCOJYKJ"</code> | ASCII5 | <code>"O&#93;BVE&#95;LXCOHYCJ"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25008320 | BCH_3 | <code>"FJHHGANBGRDUHD"</code> | ASCII5 | <code>"FJHHGQNCWRD&#93;LL"</code> | <code>1011</code> | 8 | 3/3 | no |
| 25008392 | BCH_3 | <code>"STMSAFMHGQTEIQ"</code> | ASCII5 | <code>"GT&#93;CAGLIGQVEIQ"</code> | <code>1011</code> | 7 | 3/3 | no |
| 25008576 | BCH_3 | <code>"NSZXLZZJFYLLQT"</code> | ASCII5 | <code>"MKZXNRZJFYHTAT"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25009001 | BCH_3 | <code>"TNCJHMSNFRAKBH"</code> | ASCII5 | <code>"TLCJHMSODS@KBH"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25009025 | BCH_3 | <code>"CJRKFQKDYZIKQF"</code> | ASCII5 | <code>"CJRKFQM@&#91;ZKKPV"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25009203 | BCH_3 | <code>"QKZDSQAYOGOKMG"</code> | ASCII5 | <code>"QY&#91;PAZPMKGOKMU"</code> | <code>0011</code> | 25 | 3/3 | no |
| 25009353 | BCH_3 | <code>"KQSVSSYDJWVXKF"</code> | ASCII5 | <code>"ZQSFW&#91;YEJW^Y&#91;G"</code> | <code>0111</code> | 11 | 3/3 | no |
| 25009988 | BCH_3 | <code>"HPBFYEELITEXVB"</code> | ASCII5 | <code>"H@BFYEMLIPE&#92;&#92;VB"</code> | <code>1011</code> | 5 | 3/3 | no |
| 25010044 | BCH_3 | <code>"HLMIHMRSLUHKEF"</code> | ASCII5 | <code>"@HMYXMRCLUH&#91;EV"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25010198 | BCH_3 | <code>"YHNAOVQMLZTFIQ"</code> | ASCII5 | <code>"&#91;KNAETQMM^PAM&#93;"</code> | <code>1011</code> | 17 | 3/3 | no |
| 25010212 | BCH_3 | <code>"GKFDIRBJPRDQML"</code> | ASCII5 | <code>"G&#91;F@IRJJZRDYM&#92;&#92;"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25010218 | BCH_3 | <code>"NCSQSFLAYCSMIT"</code> | ASCII5 | <code>"NC&#91;&#91;VVLGBQSMJP"</code> | <code>0111</code> | 18 | 3/3 | no |

## JPEG 15

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25003739 | BCH_SUPER | <code>"TTXJPPD"</code> | ASCII7 | <code>"&#92;u0001&#92;u001f-&#92;u0018ZQq}&#93;&#92;&#92;"</code> | <code>1111</code> | 47 | 3/3 | no |
| 25002071 | BCH_5 | <code>"FIQEDBCLWWR"</code> | ASCII5 | <code>"DIWT&#93;O@BBGSPCL"</code> | <code>0011</code> | 36 | 3/3 | no |
| 25003938 | BCH_5 | <code>"ARLRUKZIXEB"</code> | ASCII5 | <code>"BV&#93;SQIXIYGCRGZ"</code> | <code>0011</code> | 21 | 3/3 | no |
| 25007291 | BCH_5 | <code>"VQZVGHCQGFN"</code> | ASCII7 | <code>"r&#92;u0011/&gt;=Vq="</code> | <code>1001</code> | 25 | 4/5 | no |
| 25008511 | BCH_5 | <code>"XZTXPGTFOZZ"</code> | ASCII7 | <code>"K&#92;u000b&#92;u0017&#42;Q&#92;u0010&#92;u001db&#92;u0004m"</code> | <code>0011</code> | 45 | 3/3 | no |
| 25000725 | BCH_4 | <code>"XUGVRNJWGZQX"</code> | UInt64 | <code>"15374551601817563552"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25000969 | BCH_4 | <code>"XATLQFXAOVBB"</code> | ASCII5 | <code>"TCTLYFXIOVBB"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25003358 | BCH_4 | <code>"PUAUOSFYUOLZ"</code> | ASCII5 | <code>"QWUQBQRATOJRV&#95;"</code> | <code>1011</code> | 33 | 3/3 | no |
| 25005406 | BCH_4 | <code>"NQHICMGKDZHP"</code> | ASCII5 | <code>"KQHHB&#93;GMC&#92;&#92;YQ"</code> | <code>0010</code> | 18 | 4/4 | no |
| 25005853 | BCH_4 | <code>"NHZPBMJRYYBJ"</code> | ASCII5 | <code>"GHQPBMNPYXRJ"</code> | <code>0010</code> | 10 | 4/4 | no |
| 25006300 | BCH_4 | <code>"HXKKSCBRXUIU"</code> | ASCII5 | <code>"NXGKRCBSXSQU"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25007162 | BCH_4 | <code>"XSAIXWXCVMIK"</code> | UInt64 | <code>"15025237194953922201"</code> | <code>1010</code> | 27 | 4/4 | no |
| 25008604 | BCH_4 | <code>"JIFGOPUCFIDG"</code> | ASCII5 | <code>"JIGGIP&#93;C&#92;&#92;IDD"</code> | <code>1010</code> | 9 | 4/4 | no |
| 25009011 | BCH_4 | <code>"URPAIAMVKWLB"</code> | ASCII7 | <code>"b4q&#92;u0015xB&#92;txt&#93;"</code> | <code>1011</code> | 48 | 3/3 | no |
| 25009621 | BCH_4 | <code>"BDGFWFEWNFKD"</code> | ASCII5 | <code>"CDFGSBEWJFKD"</code> | <code>0110</code> | 9 | 4/4 | no |
| 25000188 | BCH_3 | <code>"QUARLGGDSDGYNX"</code> | ASCII5 | <code>"QUARLGGFPDGYFY"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25000509 | BCH_3 | <code>"EOTSVEGHUSFCJY"</code> | ASCII5 | <code>"AMUCVEGPYCNCNY"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25000968 | BCH_3 | <code>"JHZMGTXQGLEEXL"</code> | ASCII5 | <code>"JJSMOUXPANAEYB"</code> | <code>1011</code> | 15 | 3/3 | no |
| 25001276 | BCH_3 | <code>"VKZEUGWXGVCPQJ"</code> | ASCII5 | <code>"VOZDQFWZGVCPPH"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25001289 | BCH_3 | <code>"NHEXZVMWUXKRZT"</code> | ASCII5 | <code>"NX@XZPEGEXJR^^"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25001317 | BCH_3 | <code>"OOTQDUYLZYUQTG"</code> | ASCII5 | <code>"O&#93;TQ@EYDRM&#93;EUG"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25001481 | BCH_3 | <code>"JSKQNAQPBBINDL"</code> | ASCII5 | <code>"JQAQNA&#91;PJNINEL"</code> | <code>1011</code> | 8 | 3/3 | no |
| 25001766 | BCH_3 | <code>"FCQSUXXVFCRNLD"</code> | ASCII5 | <code>"FCPSYZXVNKRNFF"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25001838 | BCH_3 | <code>"TCZBDNLAPELHQG"</code> | ASCII5 | <code>"TSZ@EFMGPULHYG"</code> | <code>0111</code> | 13 | 3/3 | no |
| 25001969 | BCH_3 | <code>"TJFYXGQAFBEKHN"</code> | ASCII5 | <code>"TK@XYG&#93;@FDEOXL"</code> | <code>0111</code> | 11 | 3/3 | no |
| 25002196 | BCH_3 | <code>"ZSOTLWHAGRDHZR"</code> | ASCII5 | <code>"ZSGVMVHIGRFHZS"</code> | <code>1011</code> | 7 | 3/3 | no |
| 25002305 | BCH_3 | <code>"HMNGDLKKEFJNVY"</code> | ASCII5 | <code>"IMNFDNIKEFJNVP"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25002341 | BCH_3 | <code>"AFCKCNUMAERTVK"</code> | ASCII5 | <code>"AFCKCNTOQERTSI"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25002393 | BCH_3 | <code>"FMXRVQOTOKXQDO"</code> | ASCII5 | <code>"NMZPRQOTOKXQDL"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25002560 | BCH_3 | <code>"NTXANAAVEQWAED"</code> | ASCII5 | <code>"N&#92;&#92;ZAN@AVDSWKED"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25002589 | BCH_3 | <code>"YLXQHJHTCOMHUK"</code> | ASCII5 | <code>"IMHAJYYTCOM@BK"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25003290 | BCH_3 | <code>"PHDFTGKBHAHVYB"</code> | ASCII5 | <code>"PMDGTGJBHCBVYB"</code> | <code>1011</code> | 5 | 3/3 | no |
| 25003353 | BCH_3 | <code>"GGXHYYCHUWXDGM"</code> | ASCII5 | <code>"SGXHX&#92;&#92;BXQVXDGM"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25003446 | BCH_3 | <code>"PFDABQKDAUODZS"</code> | ASCII5 | <code>"PFEABPJDAWGDIW"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25003654 | BCH_3 | <code>"TMDONWOBMFNXYY"</code> | ASCII5 | <code>"VLAO^UOFK^HSQY"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25004117 | BCH_3 | <code>"NDNYDFIOJKQLKU"</code> | ASCII5 | <code>"FDOYDFAJNKQHKU"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25004850 | BCH_3 | <code>"VVJANDPQIRVUBU"</code> | ASCII5 | <code>"^VXPFDQCYSVEH&#93;"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25004934 | BCH_3 | <code>"VEGIQPPGAECTHC"</code> | ASCII5 | <code>"WEVGPPRGKYAQFI"</code> | <code>0011</code> | 29 | 3/3 | no |
| 25004989 | BCH_3 | <code>"WOFYBHTLAFLAGX"</code> | ASCII5 | <code>"&#95;OBQCLELAFLAEX"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25005385 | BCH_3 | <code>"FMPETSJBZEOMIA"</code> | ASCII5 | <code>"BOPDTCJV&#91;HOM@A"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25005452 | BCH_3 | <code>"XAOGTMKLFSHGOZ"</code> | ASCII5 | <code>"XCOG&#92;&#92;MKMDSBGOX"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25005515 | BCH_3 | <code>"JCCVTPBNJJVOUQ"</code> | ASCII5 | <code>"PBG&#92;&#92;QLZ^EX&#91;M&#95;S"</code> | <code>0111</code> | 34 | 2/3 | no |
| 25005707 | BCH_3 | <code>"XKKZSDBAUOQAQI"</code> | ASCII5 | <code>"^YNJSOPHF&#91;RE&#91;B"</code> | <code>0111</code> | 32 | 3/3 | no |
| 25005801 | BCH_3 | <code>"NAQQEDRBXITADG"</code> | ASCII5 | <code>"F@CSGDPBXID@FG"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25005889 | BCH_3 | <code>"VCVLSRBRRULAOD"</code> | ASCII5 | <code>"&#95;DVLCRERRQL@OL"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25005970 | BCH_3 | <code>"ZUXSXLENQCCEYT"</code> | ASCII5 | <code>"RMTA@H^VACJ&#93;PG"</code> | <code>0011</code> | 31 | 3/3 | no |
| 25006281 | BCH_3 | <code>"WBJNKIELSPSQIG"</code> | ASCII5 | <code>"VBJJ&#91;IDLRPSQIW"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006588 | BCH_3 | <code>"DTRPGHQNJXFIOY"</code> | ASCII5 | <code>"DTRHNHINHIF@OY"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25006659 | BCH_3 | <code>"ECZWTLLKFSVLRR"</code> | ASCII5 | <code>"@GRJKIHBZUSHD&#95;"</code> | <code>0111</code> | 38 | 3/3 | no |
| 25006754 | BCH_3 | <code>"PGSSXUSKOGEEVN"</code> | ASCII5 | <code>"XESQHQSK&#93;GEV&#95;L"</code> | <code>0111</code> | 19 | 3/3 | no |
| 25006801 | BCH_3 | <code>"RJQIERCYLDPCDD"</code> | ASCII5 | <code>"R^YIASGYLLPC@L"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25006849 | BCH_3 | <code>"EZHULXZPSVKGUJ"</code> | ASCII5 | <code>"AXJULYZQ&#91;V&#91;G@J"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25006872 | BCH_3 | <code>"OLWMEXKQIAIJAP"</code> | ASCII5 | <code>"OLWIIXNSIAAJAP"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25006945 | BCH_3 | <code>"OJKUVXIEJRRBMR"</code> | ASCII5 | <code>"OJKUFXIMJZR@MR"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25007768 | BCH_3 | <code>"MYBVEGMZCOJYKJ"</code> | ASCII5 | <code>"KYFFESMJKOHXKI"</code> | <code>0011</code> | 14 | 2/3 | yes |
| 25008091 | BCH_3 | <code>"GOXSEQUEFSEIYI"</code> | ASCII7 | <code>"i&#91;,'&#92;b&#92;u00150&#92;u0007VZ"</code> | <code>0111</code> | 44 | 3/3 | no |
| 25008169 | BCH_3 | <code>"QWNCGGCELPBQUX"</code> | ASCII7 | <code>"Fw&#92;u0006)g5H&#92;u0005&#92;r("</code> | <code>0111</code> | 6 | 3/3 | no |
| 25008665 | BCH_3 | <code>"OMGBKVBUSGDUUR"</code> | ASCII5 | <code>"MMGBFTBUCO@EU"</code> | <code>1011</code> | 11 | 3/3 | no |
| 25008773 | BCH_3 | <code>"NPTNBVXRXEJUMZ"</code> | ASCII5 | <code>"^P&#92;&#92;N@^RPY&#93;NDNZ"</code> | <code>1011</code> | 16 | 3/3 | no |
| 25009005 | BCH_3 | <code>"ILUOGKGOOQZRHG"</code> | ASCII5 | <code>"MHA^G&#91;M&#95;&#95;QZRLI"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25009138 | BCH_3 | <code>"AHJIJFCZTTFEEO"</code> | ASCII5 | <code>"@HZAJDA^TTBAAO"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25009360 | BCH_3 | <code>"QHCCXONUNKDKHU"</code> | ASCII5 | <code>"@HCCXONENKDIHQ"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25009519 | BCH_3 | <code>"YVLBIJVWZQEGDX"</code> | ASCII6 | <code>"!9#(C66X;M"</code> | <code>0010</code> | 36 | 4/4 | no |
| 25009956 | BCH_3 | <code>"UMUQFKEAMZWSYI"</code> | ASCII5 | <code>"GIEQGKDIMZWSYI"</code> | <code>0011</code> | 6 | 3/3 | no |

## JPEG 10

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001453 | BCH_5 | <code>"QCEWOHGPNCB"</code> | ASCII5 | <code>"UCPRHHG@HCCVFV"</code> | <code>0011</code> | 20 | 3/3 | no |
| 25004746 | BCH_5 | <code>"QIHBIFJSOFB"</code> | ASCII5 | <code>"RLLNZDJUGNBRCJ"</code> | <code>0011</code> | 26 | 3/3 | no |
| 25009021 | BCH_5 | <code>"QVAUZQZPHYH"</code> | ASCII5 | <code>"SKIVNAQPYSDO&#92;&#92;@"</code> | <code>0111</code> | 36 | 3/3 | no |
| 25000223 | BCH_4 | <code>"JVEPWJQLMHHC"</code> | ASCII5 | <code>"HV&#92;&#92;OTCVGTIAEZG"</code> | <code>1011</code> | 45 | 3/3 | no |
| 25000419 | BCH_4 | <code>"QZTRJRTPFAIX"</code> | UInt64 | <code>"15377610934426140368"</code> | <code>1010</code> | 41 | 4/4 | no |
| 25001800 | BCH_4 | <code>"AQBANCUQBJAT"</code> | UInt64 | <code>"9870014099385009132"</code> | <code>0110</code> | 28 | 4/4 | no |
| 25005705 | BCH_4 | <code>"TUTWXXNPCGHF"</code> | ASCII5 | <code>"TUUVZXNA&#91;SHF"</code> | <code>0110</code> | 12 | 4/4 | no |
| 25006227 | BCH_4 | <code>"WSBRXFSGMDCS"</code> | ASCII5 | <code>"RJTPIRC&#93;PCK"</code> | <code>1101</code> | 39 | 5/5 | no |
| 25008026 | BCH_4 | <code>"ZTTOUHNOHIAK"</code> | ASCII5 | <code>"J&#93;GMEHOCL&#92;&#92;A&#91;Q&#93;"</code> | <code>0011</code> | 27 | 3/3 | no |
| 25000020 | BCH_3 | <code>"QBWEWWHQPZKZKM"</code> | ASCII5 | <code>"QSUEWGJAXXOPOM"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25000188 | BCH_3 | <code>"QUARLGGDSDGYNX"</code> | ASCII5 | <code>"@MDSLSBLBEO&#92;&#92;FX"</code> | <code>1111</code> | 23 | 3/3 | no |
| 25000311 | BCH_3 | <code>"EOWFYSJIYDSEOZ"</code> | UInt64 | <code>"9993779407700169460"</code> | <code>0010</code> | 37 | 4/4 | no |
| 25000869 | BCH_3 | <code>"TRDBSNTNYZPGYF"</code> | ASCII5 | <code>"YCHRTJQ@ZHQIAV"</code> | <code>0011</code> | 35 | 3/3 | no |
| 25001138 | BCH_3 | <code>"MPEGXYTFPTNUYN"</code> | ASCII5 | <code>"NTEU&#93;&#93;Y&#92;&#92;Z@KYSJ"</code> | <code>1011</code> | 33 | 3/3 | no |
| 25001545 | BCH_3 | <code>"GXFOTWWJAFGCSH"</code> | ASCII5 | <code>"FZ^CD^VMLCB@AH"</code> | <code>0011</code> | 25 | 3/3 | no |
| 25002241 | BCH_3 | <code>"MPKOAIPBGPVAFX"</code> | ASCII5 | <code>"LRJFAK@BFPVIFL"</code> | <code>0111</code> | 12 | 3/3 | no |
| 25002270 | BCH_3 | <code>"AQVOAHSEJJPTNE"</code> | ASCII7 | <code>".&#92;u000f6:&#92;u0012&#92;u001757+&#92;u000f"</code> | <code>0011</code> | 26 | 3/3 | no |
| 25003224 | BCH_3 | <code>"AKGDCDQTIYGJOI"</code> | ASCII5 | <code>"XKGDO@PTAXFJMY"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25004086 | BCH_3 | <code>"XPTCSDAMGBJCFK"</code> | ASCII5 | <code>"HPV&#91;K@PMGVZOTO"</code> | <code>0111</code> | 21 | 3/3 | no |
| 25004148 | BCH_3 | <code>"TKBRUAEBOMFAKV"</code> | ASCII5 | <code>"WKCVUAMBKTFAJV"</code> | <code>1011</code> | 12 | 3/3 | no |
| 25005324 | BCH_3 | <code>"RKPUWGWOLHLUJW"</code> | ASCII5 | <code>"Z&#91;C&#93;TKVOD&#92;&#92;LRJW"</code> | <code>1011</code> | 19 | 3/3 | no |
| 25005827 | BCH_3 | <code>"IUPJYZZXFLQUWQ"</code> | ASCII7 | <code>"%X/bm&#92;u0011wK&#92;u001f&#91;"</code> | <code>1011</code> | 38 | 3/3 | no |
| 25006148 | BCH_3 | <code>"BBEFRVZAQPBGEO"</code> | ASCII5 | <code>"B@IJPVLAQRHGAO"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25006186 | BCH_3 | <code>"GJQVFKWECVSVEX"</code> | ASCII5 | <code>"GJUVVKWAIVWRGX"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25006516 | BCH_3 | <code>"LFQVTUTLMEDCSJ"</code> | ASCII5 | <code>"HGSFZUTL&#93;BL@C^"</code> | <code>0011</code> | 21 | 3/3 | no |
| 25006840 | BCH_3 | <code>"MPIZWNNAJPRAZW"</code> | ASCII5 | <code>"O@K&#91;WNJACXRKZQ"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25007348 | BCH_3 | <code>"VMDSEOUMFHKVXQ"</code> | ASCII5 | <code>"FL&#92;&#92;SU&#95;DITLIVHQ"</code> | <code>1011</code> | 13 | 3/3 | no |
| 25007893 | BCH_3 | <code>"WBOVSMJVBRKRRO"</code> | ASCII5 | <code>"WGDVTDJNHVIPTI"</code> | <code>0011</code> | 27 | 3/3 | no |
| 25009472 | BCH_3 | <code>"QQYAQEVRJWLCGA"</code> | ASCII5 | <code>"BYYAAAVRJWLCOW"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25009996 | BCH_3 | <code>"TDQMILKYDOIZFZ"</code> | ASCII5 | <code>"RDX&#93;ALAIF&#95;IZFN"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25010172 | BCH_3 | <code>"MZFJCOHBBYTPBD"</code> | ASCII5 | <code>"Q&#95;MBIE&#93;N&#91;&#95;B@ZR"</code> | <code>0111</code> | 40 | 3/3 | no |

## JPEG 5

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001932 | BCH_SUPER | <code>"SAAGMMK"</code> | ASCII5 | <code>"UYL&#92;&#92;IDYW&#91;&#92;&#92;&#91;X&#91;I"</code> | <code>1111</code> | 36 | 3/3 | no |
| 25004876 | BCH_SUPER | <code>"PSDMUJV"</code> | ASCII7 | <code>"YC8?h&#92;n&#92;u0004/3"</code> | <code>1010</code> | 52 | 4/4 | no |
| 25009438 | BCH_5 | <code>"YKNDGCPPMBU"</code> | UInt64 | <code>"11357922028075802812"</code> | <code>0110</code> | 45 | 4/4 | no |
| 25007463 | BCH_4 | <code>"NBVBFDKCSFTI"</code> | ASCII7 | <code>"&#92;u0006&#92;u0010UKU(&#92;u001bMAM"</code> | <code>1011</code> | 57 | 3/3 | no |
| 25000274 | BCH_3 | <code>"UWVRYJRQQOHIRJ"</code> | ASCII7 | <code>"?&#92;u001e&#92;u0004&#93;fQ#&#92;fD^"</code> | <code>0111</code> | 40 | 3/3 | no |
| 25000954 | BCH_3 | <code>"MMDDPIJHUGKXLN"</code> | ASCII7 | <code>"+L4Qm&#92;u0013jP&#124;"</code> | <code>0010</code> | 56 | 4/4 | no |
| 25005344 | BCH_3 | <code>"ORTTYMUPMRSPTY"</code> | ASCII5 | <code>"CTUDIETYHVWHLQ"</code> | <code>0011</code> | 28 | 3/3 | no |
| 25006590 | BCH_3 | <code>"SBEICXIESSWZOV"</code> | ASCII7 | <code>"C&#92;u0007nDH-&#92;u0015&#92;u001b&#92;u001c"</code> | <code>1110</code> | 50 | 4/4 | no |
| 25007749 | BCH_3 | <code>"RGBGVEDPYRVMTH"</code> | ASCII5 | <code>"&#92;&#92;UPQUSDVQRZFTI"</code> | <code>0111</code> | 30 | 2/3 | no |
| 25007869 | BCH_3 | <code>"DSNMXERQIUQMDA"</code> | ASCII7 | <code>"&#92;u0013?&#124;H&#92;"O~nx@"</code> | <code>0011</code> | 25 | 3/3 | no |
