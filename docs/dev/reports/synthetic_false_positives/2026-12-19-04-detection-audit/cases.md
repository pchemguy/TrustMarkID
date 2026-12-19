# Every Adobe detection on the independent controls

[Summary](README.md) · [Accepted identifiers](README.md#all-31-accepted-identifiers) · [All packet data](evidence/detections.csv) · [Interactive HTML](TrustMarkID-detection-audit.html)

Each row is one detection using the corrected decoder. **Bold** types mark TrustMarkID acceptance. Other rows name the first failing check. For selector failures, the protected `ss` comes first, followed by the version selector. Positions are zero-based, counted left to right from the first payload bit. Payload and ECC give the number of differences in each field. Distance, reported corrections and capacity are separate bit counts.

[Run 01](#run-01) · [Run 02](#run-02) · [Run 03](#run-03) · [Run 04](#run-04) · [Run 05](#run-05) · [Run 06](#run-06) · [Run 07](#run-07) · [Run 08](#run-08) · [Run 09](#run-09) · [Run 10](#run-10)

## Run 01

42 detections from 42 sources. TrustMarkID accepted 2.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0023.png | 21010023 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 8, 25, 31, 39 | **UInt64** |
| 0027.jpg | 21010027 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 37, 68, 84 | ASCII6 padding |
| 0051.jpg | 21010051 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 6, 10, 63 | Selector 00 vs 11 |
| 0116.png | 21010116 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 11, 15, 37 | Selector 01 vs 11 |
| 0167.jpg | 21010167 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 27, 29, 86 | Selector 01 vs 11 |
| 0195.jpg | 21010195 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 28, 51, 88 | Selector 01 vs 11 |
| 0201.png | 21010201 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 55, 63, 72, 92 | Selector 01 vs 10 |
| 0225.png | 21010225 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 9, 14, 19 | Selector 00 vs 11 |
| 0244.jpg | 21010244 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 24, 45, 56 | ASCII5 end bit |
| 0287.png | 21010287 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 9, 52, 94 | Selector 01 vs 11 |
| 0300.png | 21010300 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 28, 49, 69 | ASCII6 padding |
| 0312.png | 21010312 | BCH_5 | 2 | 2 | 4 | 4 | 5 | 22, 48, 67, 79 | Selector 00 vs 01 |
| 0393.png | 21010393 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 10, 30, 85, 88 | Selector 01 vs 10 |
| 0418.png | 21010418 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 15, 23, 24, 53 | Selector 11 vs 10 |
| 0431.png | 21010431 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 21, 68, 88 | ASCII7 end bit |
| 0502.jpg | 21010502 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 4, 66, 94 | Selector 10 vs 11 |
| 0522.png | 21010522 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 20, 50, 82 | Selector 10 vs 11 |
| 0614.png | 21010614 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 9, 13, 75 | Selector 01 vs 11 |
| 0649.jpg | 21010649 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 4, 6, 13, 49 | Selector 01 vs 10 |
| 0674.jpg | 21010674 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 20, 48, 61, 66 | Selector 00 vs 10 |
| 0752.jpg | 21010752 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 15, 62, 68 | Selector 01 vs 11 |
| 0758.jpg | 21010758 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 58, 86, 87 | Selector 00 vs 11 |
| 0771.jpg | 21010771 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 28, 42, 85 | Selector 01 vs 11 |
| 0784.png | 21010784 | BCH_3 | 2 | 0 | 2 | 2 | 3 | 27, 46 | Selector 01 vs 11 |
| 0788.png | 21010788 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 15, 16, 93 | Selector 01 vs 11 |
| 0795.png | 21010795 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 43, 47, 67 | Selector 00 vs 11 |
| 0800.jpg | 21010800 | BCH_4 | 1 | 3 | 4 | 4 | 4 | 65, 77, 80, 84 | Selector 00 vs 10 |
| 0851.png | 21010851 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 18, 30, 69, 82 | Selector 00 vs 10 |
| 0855.jpg | 21010855 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 56, 66, 79, 95 | Selector 01 vs 10 |
| 0860.jpg | 21010860 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 37, 67, 69 | Selector 00 vs 11 |
| 0871.png | 21010871 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 27, 69, 94 | Selector 01 vs 11 |
| 0875.jpg | 21010875 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 2, 40, 53, 63 | Selector 00 vs 10 |
| 0879.jpg | 21010879 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 13, 80, 94 | Selector 00 vs 11 |
| 0923.jpg | 21010923 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 50, 52, 76, 77 | Selector 00 vs 10 |
| 0938.png | 21010938 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 41, 49, 67, 83 | Selector 00 vs 10 |
| 0946.jpg | 21010946 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 41, 42, 49 | Selector 01 vs 11 |
| 0965.png | 21010965 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 28, 60, 68 | Selector 01 vs 11 |
| 0967.png | 21010967 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 14, 42, 63, 64 | Selector 11 vs 10 |
| 0976.png | 21010976 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 16, 21, 75 | Selector 01 vs 11 |
| 0988.png | 21010988 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 28, 66, 71 | **ASCII7** |
| 0996.png | 21010996 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 17, 28, 54, 94 | Selector 01 vs 10 |
| 1015.jpg | 21011015 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 70, 88, 92 | Selector 00 vs 11 |

## Run 02

45 detections from 44 sources. TrustMarkID accepted 3.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0001.png | 21020001 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 48, 51, 64, 66 | Selector 00 vs 10 |
| 0039.png | 21020039 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 6, 18, 24 | ASCII5 end bit |
| 0042.png | 21020042 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 3, 64, 67, 95 | Selector 00 vs 10 |
| 0075.png | 21020075 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 57, 67, 88 | Selector 01 vs 11 |
| 0136.jpg | 21020136 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 7, 43 | Selector 00 vs 11 |
| 0144.png | 21020144 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 12, 21, 83 | Selector 00 vs 11 |
| 0147.png | 21020147 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 41, 58, 65 | Selector 00 vs 11 |
| 0208.png | 21020208 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 41, 77, 85 | Selector 00 vs 11 |
| 0218.jpg | 21020218 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 40, 76, 91 | Selector 01 vs 11 |
| 0238.png | 21020238 | BCH_4 | 1 | 2 | 3 | 3 | 4 | 8, 77, 89 | **ASCII7** |
| 0248.jpg | 21020248 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 30, 57, 71 | Selector 00 vs 11 |
| 0255.jpg | 21020255 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 36, 52 | ASCII7 end bit |
| 0300.png | 21020300 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 7, 30, 49, 80 | Selector 11 vs 10 |
| 0308.jpg | 21020308 | BCH_3 | 0 | 3 | 3 | 3 | 3 | 78, 79, 92 | Selector 00 vs 11 |
| 0313.jpg | 21020313 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 22, 78, 92 | Selector 01 vs 11 |
| 0335.png | 21020335 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 10, 41 | Selector 01 vs 11 |
| 0370.png | 21020370 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 7, 19, 30, 74 | Selector 01 vs 10 |
| 0388.png | 21020388 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 26, 73, 83 | Selector 10 vs 11 |
| 0400.jpg | 21020400 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 18, 26, 28, 82 | Selector 11 vs 10 |
| 0475.jpg | 21020475 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 1, 37, 85, 93 | **UInt64** |
| 0480.png | 21020480 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 65, 70 | Selector 10 vs 11 |
| 0492.png | 21020492 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 7, 61, 81 | Selector 10 vs 11 |
| 0493.jpg | 21020493 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 14, 32, 59 | Selector 10 vs 11 |
| 0544.png | 21020544 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 30, 54, 83 | Selector 01 vs 11 |
| 0552.png | 21020552 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 12, 23, 52, 87 | Selector 01 vs 10 |
| 0559.png | 21020559 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 18, 65 | Selector 01 vs 11 |
| 0602.png | 21020602 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 8, 23, 84 | Selector 00 vs 11 |
| 0603.png | 21020603 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 37, 41, 73 | Selector 01 vs 11 |
| 0664.png | 21020664 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 11, 12, 39, 49 | Selector 00 vs 10 |
| 0737.jpg | 21020737 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 23, 26, 56 | Selector 00 vs 11 |
| 0740.png | 21020740 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 33, 54, 80 | Selector 00 vs 11 |
| 0759.png | 21020759 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 5, 31, 50 | Selector 00 vs 11 |
| 0788.png | 21020788 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 42, 63, 83 | Selector 00 vs 11 |
| 0807.jpg | 21020807 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 9, 10, 25, 65 | Selector 00 vs 10 |
| 0871.png | 21020871 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 42, 62 | Selector 01 vs 11 |
| 0871.jpg | 21020871 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 27, 33, 74 | Selector 01 vs 11 |
| 0876.jpg | 21020876 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 13, 34, 41 | Integer width |
| 0883.jpg | 21020883 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 15, 44 | ASCII6 padding |
| 0894.png | 21020894 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 12, 50, 67, 72 | ASCII7 end bit |
| 0905.png | 21020905 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 30, 34, 93 | **ASCII7** |
| 1002.png | 21021002 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 1, 27, 74 | Selector 00 vs 11 |
| 1003.png | 21021003 | BCH_3 | 1 | 1 | 2 | 2 | 3 | 61, 95 | Selector 01 vs 11 |
| 1008.jpg | 21021008 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 18, 33, 40 | Selector 01 vs 11 |
| 1009.png | 21021009 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 29, 47, 61, 80 | Selector 11 vs 10 |
| 1016.png | 21021016 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 25, 30, 72 | Selector 00 vs 11 |

## Run 03

30 detections from 30 sources. TrustMarkID accepted 1.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0055.png | 21030055 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 32, 34, 41, 44 | Selector 00 vs 10 |
| 0085.png | 21030085 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 17, 45, 64 | Selector 10 vs 11 |
| 0104.png | 21030104 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 10, 41, 95 | Selector 01 vs 11 |
| 0127.png | 21030127 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 36, 47, 85 | Selector 01 vs 11 |
| 0129.jpg | 21030129 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 10, 44, 83 | Selector 00 vs 11 |
| 0203.jpg | 21030203 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 19, 63, 91 | Selector 01 vs 11 |
| 0305.png | 21030305 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 0, 48, 56, 75 | Selector 11 vs 10 |
| 0344.jpg | 21030344 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 5, 70 | ASCII6 padding |
| 0383.png | 21030383 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 2, 32, 37 | ASCII6 padding |
| 0405.jpg | 21030405 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 30, 42, 90 | Selector 00 vs 11 |
| 0411.png | 21030411 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 56, 84, 86 | Selector 01 vs 11 |
| 0431.png | 21030431 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 28, 35 | Selector 00 vs 11 |
| 0447.jpg | 21030447 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 32, 49, 51 | Selector 01 vs 11 |
| 0448.jpg | 21030448 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 43, 66, 74 | Selector 00 vs 11 |
| 0463.jpg | 21030463 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 43, 62, 78 | Selector 01 vs 11 |
| 0582.jpg | 21030582 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 14, 42, 58, 85 | Selector 01 vs 10 |
| 0604.png | 21030604 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 27, 33, 47 | Selector 00 vs 11 |
| 0614.jpg | 21030614 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 31, 47 | Selector 01 vs 11 |
| 0649.png | 21030649 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 29, 46, 69, 94 | Selector 11 vs 10 |
| 0678.png | 21030678 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 6, 47, 56, 58 | Selector 11 vs 10 |
| 0680.png | 21030680 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 58, 69, 72 | Selector 01 vs 11 |
| 0751.jpg | 21030751 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 40, 44, 90 | Selector 01 vs 11 |
| 0769.png | 21030769 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 3, 34, 54 | ASCII5 end bit |
| 0800.jpg | 21030800 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 7, 26, 77 | Selector 01 vs 11 |
| 0814.jpg | 21030814 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 8, 10, 58, 79 | **ASCII7** |
| 0837.jpg | 21030837 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 27, 28, 89 | Selector 10 vs 11 |
| 0892.jpg | 21030892 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 9, 74, 84 | Selector 01 vs 11 |
| 0910.jpg | 21030910 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 13, 43, 73 | Selector 01 vs 11 |
| 0919.jpg | 21030919 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 37, 65, 80 | Selector 10 vs 11 |
| 1016.png | 21031016 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 46, 60, 72, 92 | Selector 01 vs 10 |

## Run 04

36 detections from 35 sources. TrustMarkID accepted 4.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0011.jpg | 21040011 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 2, 28, 53, 62 | Selector 11 vs 10 |
| 0040.jpg | 21040040 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 27, 50, 88 | **ASCII7** |
| 0087.png | 21040087 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 7, 19, 70, 88 | **ASCII7** |
| 0192.jpg | 21040192 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 59, 72, 75 | Selector 01 vs 11 |
| 0235.jpg | 21040235 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 3, 15, 41, 62 | ASCII6 padding |
| 0237.jpg | 21040237 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 21, 54, 90 | Selector 00 vs 11 |
| 0248.png | 21040248 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 30, 40, 51 | Selector 01 vs 11 |
| 0253.png | 21040253 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 34, 64, 95 | Selector 01 vs 11 |
| 0260.png | 21040260 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 25, 59, 94 | Selector 01 vs 11 |
| 0264.png | 21040264 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 12, 14, 22, 64 | Selector 00 vs 10 |
| 0268.jpg | 21040268 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 7, 42, 67, 87 | Selector 01 vs 10 |
| 0284.jpg | 21040284 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 50, 53, 61 | ASCII5 end bit |
| 0312.png | 21040312 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 11, 38, 68 | Selector 01 vs 11 |
| 0320.png | 21040320 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 55, 58, 74 | Selector 01 vs 11 |
| 0350.jpg | 21040350 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 30, 34, 55 | Selector 10 vs 11 |
| 0405.png | 21040405 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 5, 18, 29, 88 | Selector 01 vs 10 |
| 0420.jpg | 21040420 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 50, 75, 76 | **ASCII5** |
| 0427.jpg | 21040427 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 6, 25, 70 | Selector 10 vs 11 |
| 0430.jpg | 21040430 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 55, 76, 78 | Selector 01 vs 11 |
| 0439.png | 21040439 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 31, 54, 74 | Selector 01 vs 11 |
| 0484.jpg | 21040484 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 2, 16, 58 | Selector 01 vs 11 |
| 0491.jpg | 21040491 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 4, 19, 61, 83 | Selector 01 vs 10 |
| 0499.jpg | 21040499 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 6, 38, 81 | Integer width |
| 0560.jpg | 21040560 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 8, 56, 68, 77 | Selector 01 vs 10 |
| 0583.png | 21040583 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 35, 48, 79 | Selector 01 vs 11 |
| 0640.jpg | 21040640 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 28, 40, 87 | Selector 00 vs 11 |
| 0697.jpg | 21040697 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 8, 42 | Selector 01 vs 11 |
| 0723.png | 21040723 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 16, 68, 70 | Selector 00 vs 11 |
| 0739.png | 21040739 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 14, 82, 88 | Selector 01 vs 11 |
| 0748.jpg | 21040748 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 27, 62, 75 | Selector 01 vs 11 |
| 0762.jpg | 21040762 | BCH_4 | 2 | 1 | 3 | 3 | 4 | 46, 53, 70 | **ASCII7** |
| 0794.png | 21040794 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 13, 50, 52, 60 | Selector 00 vs 10 |
| 0798.png | 21040798 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 12, 43, 93 | Selector 10 vs 11 |
| 0798.jpg | 21040798 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 24, 36, 85 | Selector 10 vs 11 |
| 0845.jpg | 21040845 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 2, 23, 82, 89 | Selector 01 vs 10 |
| 0980.jpg | 21040980 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 9, 57, 63 | Selector 01 vs 11 |

## Run 05

45 detections from 45 sources. TrustMarkID accepted 6.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0012.png | 21050012 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 39, 74, 93 | Selector 01 vs 11 |
| 0035.png | 21050035 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 63, 82, 93 | Selector 01 vs 11 |
| 0081.png | 21050081 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 54, 81, 94 | Selector 01 vs 11 |
| 0097.jpg | 21050097 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 1, 27, 77, 89 | **UInt64** |
| 0098.jpg | 21050098 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 1, 26, 54 | ASCII6 padding |
| 0103.png | 21050103 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 29, 48, 92, 94 | Selector 11 vs 10 |
| 0139.png | 21050139 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 13, 22, 24 | Selector 01 vs 11 |
| 0148.jpg | 21050148 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 16, 62, 84 | **ASCII5** |
| 0156.jpg | 21050156 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 10, 31, 34 | Selector 10 vs 11 |
| 0183.png | 21050183 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 23, 54, 88 | Selector 00 vs 11 |
| 0208.png | 21050208 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 63, 70, 80 | Selector 01 vs 11 |
| 0216.jpg | 21050216 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 14, 18, 72 | Selector 00 vs 11 |
| 0228.png | 21050228 | BCH_3 | 2 | 0 | 2 | 2 | 3 | 30, 64 | Selector 01 vs 11 |
| 0242.png | 21050242 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 3, 23, 51, 73 | Selector 00 vs 10 |
| 0256.jpg | 21050256 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 25, 28, 63 | Selector 01 vs 11 |
| 0370.jpg | 21050370 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 51, 70 | Selector 01 vs 11 |
| 0390.jpg | 21050390 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 30, 34, 84 | ASCII6 padding |
| 0435.jpg | 21050435 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 62, 77, 94 | Selector 10 vs 11 |
| 0495.jpg | 21050495 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 5, 65, 76 | Selector 01 vs 11 |
| 0535.jpg | 21050535 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 9, 22, 47, 75 | **ASCII7** |
| 0567.jpg | 21050567 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 9, 17, 21 | Selector 01 vs 11 |
| 0602.jpg | 21050602 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 67, 71, 81 | Selector 00 vs 11 |
| 0607.jpg | 21050607 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 43, 51, 68, 79 | ASCII7 end bit |
| 0622.jpg | 21050622 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 2, 42, 60 | Integer width |
| 0643.jpg | 21050643 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 14, 49, 59 | Integer width |
| 0658.png | 21050658 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 6, 37, 79 | Selector 01 vs 11 |
| 0698.png | 21050698 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 11, 43, 54 | Integer width |
| 0711.jpg | 21050711 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 7, 41 | Selector 10 vs 11 |
| 0746.png | 21050746 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 27, 64, 76, 77 | **ASCII7** |
| 0755.jpg | 21050755 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 8, 55, 72, 92 | **UInt64** |
| 0759.jpg | 21050759 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 13, 22, 45, 64 | Selector 01 vs 10 |
| 0778.png | 21050778 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 44, 58, 84 | Integer width |
| 0814.jpg | 21050814 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 16, 27, 36 | **ASCII7** |
| 0846.png | 21050846 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 11, 52, 74, 90 | Selector 00 vs 10 |
| 0883.jpg | 21050883 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 11, 34, 70 | Selector 00 vs 11 |
| 0894.jpg | 21050894 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 30, 33, 67, 69 | ASCII7 end bit |
| 0907.jpg | 21050907 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 11, 55, 73, 83 | Selector 11 vs 10 |
| 0936.png | 21050936 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 31, 39, 44 | Selector 01 vs 11 |
| 0943.png | 21050943 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 16, 45, 58 | Selector 01 vs 11 |
| 0948.jpg | 21050948 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 20, 27, 54, 93 | Selector 00 vs 10 |
| 0971.png | 21050971 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 9, 16, 31 | Selector 01 vs 11 |
| 0982.png | 21050982 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 44, 65, 90, 93 | ASCII7 end bit |
| 0998.jpg | 21050998 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 1, 25, 73, 85 | Selector 11 vs 10 |
| 1010.jpg | 21051010 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 8, 13, 68, 77 | Selector 01 vs 10 |
| 1011.jpg | 21051011 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 44, 48, 77 | Selector 10 vs 11 |

## Run 06

37 detections from 37 sources. TrustMarkID accepted 1.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0012.jpg | 21060012 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 6, 27, 45 | Selector 10 vs 11 |
| 0071.png | 21060071 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 45, 87, 90 | Selector 00 vs 11 |
| 0082.png | 21060082 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 2, 12, 39, 44 | Selector 01 vs 10 |
| 0084.jpg | 21060084 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 47, 74, 89 | Selector 01 vs 11 |
| 0091.jpg | 21060091 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 30, 39, 64, 73 | **ASCII7** |
| 0155.png | 21060155 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 18, 81, 89 | Selector 01 vs 11 |
| 0196.jpg | 21060196 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 16, 18, 70 | Selector 10 vs 11 |
| 0238.png | 21060238 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 10, 15, 18, 83 | Selector 00 vs 10 |
| 0252.jpg | 21060252 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 2, 21, 23 | Selector 01 vs 11 |
| 0262.jpg | 21060262 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 11, 46 | Selector 10 vs 11 |
| 0274.jpg | 21060274 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 8, 13, 29, 43 | Selector 01 vs 10 |
| 0315.jpg | 21060315 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 13, 41, 91 | Selector 10 vs 11 |
| 0382.jpg | 21060382 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 29, 54, 94 | Selector 00 vs 11 |
| 0385.jpg | 21060385 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 23, 48, 57, 68 | Selector 00 vs 10 |
| 0402.jpg | 21060402 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 13, 38, 73, 77 | Selector 11 vs 10 |
| 0426.jpg | 21060426 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 1, 51, 59, 83 | Selector 00 vs 10 |
| 0429.jpg | 21060429 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 20, 24, 44, 53 | Selector 00 vs 10 |
| 0431.jpg | 21060431 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 10, 12, 24 | ASCII6 padding |
| 0435.png | 21060435 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 63, 65, 94 | ASCII7 end bit |
| 0472.jpg | 21060472 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 19, 29, 44 | Selector 01 vs 11 |
| 0474.png | 21060474 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 17, 26, 30, 31 | Selector 11 vs 10 |
| 0476.jpg | 21060476 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 45, 83, 92 | Selector 01 vs 11 |
| 0491.jpg | 21060491 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 40, 66, 72 | Selector 01 vs 11 |
| 0504.png | 21060504 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 13, 74, 82 | Selector 01 vs 11 |
| 0547.jpg | 21060547 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 25, 44, 91 | ASCII7 end bit |
| 0626.png | 21060626 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 13, 81, 89 | Selector 00 vs 11 |
| 0638.jpg | 21060638 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 4, 53, 69, 90 | Selector 01 vs 10 |
| 0659.png | 21060659 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 36, 46, 59, 67 | Selector 00 vs 10 |
| 0681.jpg | 21060681 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 31, 65, 93 | ASCII7 end bit |
| 0719.jpg | 21060719 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 1, 52, 87 | ASCII6 padding |
| 0720.jpg | 21060720 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 0, 38, 62, 72 | Selector 11 vs 10 |
| 0751.jpg | 21060751 | BCH_4 | 1 | 3 | 4 | 4 | 4 | 49, 73, 74, 85 | Selector 11 vs 10 |
| 0770.jpg | 21060770 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 2, 15, 25, 89 | Selector 11 vs 10 |
| 0878.png | 21060878 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 26, 27, 40, 77 | ASCII7 end bit |
| 0912.png | 21060912 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 20, 28, 42 | Selector 01 vs 11 |
| 0973.jpg | 21060973 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 30, 53, 55, 75 | Selector 00 vs 10 |
| 1011.jpg | 21061011 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 45, 59, 65 | ASCII7 end bit |

## Run 07

59 detections from 57 sources. TrustMarkID accepted 4.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0031.jpg | 21070031 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 0, 55, 64, 84 | Selector 01 vs 10 |
| 0068.jpg | 21070068 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 30, 56, 61, 68 | Selector 01 vs 10 |
| 0070.jpg | 21070070 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 16, 27, 30, 55 | Selector 00 vs 10 |
| 0081.jpg | 21070081 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 15, 42, 62 | Selector 00 vs 11 |
| 0106.png | 21070106 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 40, 47, 74, 90 | **ASCII7** |
| 0135.png | 21070135 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 15, 18, 73, 83 | ASCII6 padding |
| 0138.jpg | 21070138 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 33, 51, 92 | Selector 10 vs 11 |
| 0157.jpg | 21070157 | BCH_4 | 1 | 3 | 4 | 4 | 4 | 20, 68, 86, 87 | Selector 01 vs 10 |
| 0160.png | 21070160 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 22, 64, 71 | Selector 00 vs 11 |
| 0165.png | 21070165 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 19, 64, 83 | Selector 10 vs 11 |
| 0165.jpg | 21070165 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 41, 57, 63 | **ASCII7** |
| 0228.jpg | 21070228 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 3, 5, 72, 93 | Selector 01 vs 10 |
| 0242.png | 21070242 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 23, 36, 75 | Selector 00 vs 11 |
| 0251.jpg | 21070251 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 8, 61, 79 | ASCII5 end bit |
| 0262.jpg | 21070262 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 3, 59, 69, 84 | Selector 01 vs 10 |
| 0268.jpg | 21070268 | BCH_4 | 1 | 3 | 4 | 4 | 4 | 62, 78, 80, 86 | Selector 01 vs 10 |
| 0301.jpg | 21070301 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 9, 64, 75 | Selector 00 vs 11 |
| 0327.png | 21070327 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 19, 42, 81 | Selector 01 vs 11 |
| 0365.jpg | 21070365 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 1, 25, 56 | ASCII7 end bit |
| 0372.jpg | 21070372 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 19, 36, 46 | Selector 01 vs 11 |
| 0379.jpg | 21070379 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 33, 39, 95 | Selector 00 vs 11 |
| 0412.jpg | 21070412 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 9, 47, 63 | Selector 01 vs 11 |
| 0436.jpg | 21070436 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 32, 43, 68 | Selector 01 vs 11 |
| 0446.jpg | 21070446 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 7, 37, 58 | Selector 01 vs 11 |
| 0460.jpg | 21070460 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 28, 52 | Selector 00 vs 11 |
| 0504.png | 21070504 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 17, 21, 23 | Selector 00 vs 11 |
| 0504.jpg | 21070504 | BCH_4 | 2 | 1 | 3 | 3 | 4 | 14, 41, 94 | Selector 00 vs 10 |
| 0506.png | 21070506 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 15, 52, 63, 89 | Selector 11 vs 10 |
| 0522.jpg | 21070522 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 40, 43, 51, 64 | Selector 01 vs 10 |
| 0523.jpg | 21070523 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 2, 21, 88 | **ASCII5** |
| 0542.png | 21070542 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 26, 28, 52 | Selector 10 vs 11 |
| 0577.jpg | 21070577 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 26, 45, 64, 90 | Selector 01 vs 10 |
| 0584.png | 21070584 | BCH_3 | 0 | 3 | 3 | 3 | 3 | 78, 89, 92 | Selector 01 vs 11 |
| 0587.png | 21070587 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 0, 46, 79 | Selector 01 vs 11 |
| 0606.png | 21070606 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 3, 9, 35 | Selector 01 vs 11 |
| 0609.png | 21070609 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 47, 51, 86 | Selector 01 vs 11 |
| 0610.png | 21070610 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 6, 71, 76 | Selector 01 vs 11 |
| 0614.jpg | 21070614 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 47, 71, 89 | Selector 01 vs 11 |
| 0615.jpg | 21070615 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 14, 15, 94 | Selector 01 vs 11 |
| 0618.png | 21070618 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 14, 28, 29, 66 | Selector 00 vs 10 |
| 0641.jpg | 21070641 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 3, 17, 42, 69 | Selector 00 vs 10 |
| 0660.jpg | 21070660 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 14, 45, 56 | Selector 01 vs 11 |
| 0664.png | 21070664 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 60, 61, 68 | Selector 10 vs 11 |
| 0667.png | 21070667 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 12, 49, 51, 76 | Selector 01 vs 10 |
| 0674.png | 21070674 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 41, 63 | Selector 01 vs 11 |
| 0676.png | 21070676 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 49, 57, 87 | Selector 00 vs 11 |
| 0696.png | 21070696 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 37, 73 | **ASCII7** |
| 0777.jpg | 21070777 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 18, 88, 92 | Selector 10 vs 11 |
| 0801.png | 21070801 | BCH_4 | 2 | 1 | 3 | 3 | 4 | 50, 62, 74 | Selector 00 vs 10 |
| 0828.jpg | 21070828 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 23, 74 | Selector 01 vs 11 |
| 0848.png | 21070848 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 4, 41, 68 | Selector 01 vs 11 |
| 0862.png | 21070862 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 11, 29, 51 | Integer width |
| 0905.png | 21070905 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 2, 6, 10, 54 | Selector 01 vs 10 |
| 0922.png | 21070922 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 26, 44, 58 | Selector 01 vs 11 |
| 0930.png | 21070930 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 29, 59, 72 | Selector 01 vs 11 |
| 0932.png | 21070932 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 16, 46, 74 | Selector 01 vs 11 |
| 0935.jpg | 21070935 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 8, 26, 56, 60 | Selector 11 vs 10 |
| 0957.jpg | 21070957 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 1, 36, 82, 87 | Selector 00 vs 10 |
| 0966.jpg | 21070966 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 5, 47, 88 | Selector 01 vs 11 |

## Run 08

44 detections from 44 sources. TrustMarkID accepted 3.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0001.png | 21080001 | BCH_5 | 2 | 3 | 5 | 5 | 5 | 1, 46, 69, 70, 72 | Selector 00 vs 01 |
| 0038.jpg | 21080038 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 8, 11, 28, 42 | Selector 11 vs 10 |
| 0068.jpg | 21080068 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 58, 64 | Integer width |
| 0072.png | 21080072 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 55, 71, 91 | Selector 00 vs 11 |
| 0092.jpg | 21080092 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 27, 59, 93 | Selector 00 vs 11 |
| 0123.jpg | 21080123 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 35, 47, 58 | **ASCII7** |
| 0146.jpg | 21080146 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 44, 79, 84 | Selector 01 vs 11 |
| 0149.png | 21080149 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 7, 12, 18 | Selector 00 vs 11 |
| 0158.jpg | 21080158 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 38, 44 | Selector 00 vs 11 |
| 0173.jpg | 21080173 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 8, 11, 54, 81 | Selector 01 vs 10 |
| 0182.jpg | 21080182 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 5, 7, 22 | Selector 01 vs 11 |
| 0184.png | 21080184 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 0, 33, 76 | Selector 10 vs 11 |
| 0193.jpg | 21080193 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 7, 17, 76, 94 | Selector 01 vs 10 |
| 0264.jpg | 21080264 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 13, 14, 38 | Selector 01 vs 11 |
| 0274.jpg | 21080274 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 14, 30, 61, 66 | Selector 00 vs 10 |
| 0275.png | 21080275 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 7, 34, 92 | Selector 10 vs 11 |
| 0322.jpg | 21080322 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 26, 40, 43 | Selector 01 vs 11 |
| 0342.png | 21080342 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 42, 60, 79, 83 | Selector 01 vs 10 |
| 0371.png | 21080371 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 8, 56, 95 | Selector 01 vs 11 |
| 0379.jpg | 21080379 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 58, 68, 77 | Selector 01 vs 11 |
| 0380.jpg | 21080380 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 11, 21, 63 | Selector 01 vs 11 |
| 0472.jpg | 21080472 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 51, 83, 90 | Selector 01 vs 11 |
| 0476.jpg | 21080476 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 43, 52 | Selector 10 vs 11 |
| 0485.jpg | 21080485 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 36, 37, 74 | Selector 10 vs 11 |
| 0504.png | 21080504 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 38, 45, 52, 77 | Selector 01 vs 10 |
| 0518.jpg | 21080518 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 7, 10, 49, 72 | Selector 00 vs 10 |
| 0532.png | 21080532 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 19, 50, 77 | Selector 01 vs 11 |
| 0552.png | 21080552 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 45, 48, 63 | Selector 10 vs 11 |
| 0555.jpg | 21080555 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 41, 51, 67, 89 | Selector 01 vs 10 |
| 0566.jpg | 21080566 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 19, 20, 76, 95 | Selector 11 vs 10 |
| 0569.jpg | 21080569 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 5, 55, 60 | Selector 01 vs 11 |
| 0586.png | 21080586 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 56, 78, 84 | Selector 00 vs 11 |
| 0613.png | 21080613 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 16, 22, 26, 31 | Selector 11 vs 10 |
| 0649.jpg | 21080649 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 1, 55, 85 | Selector 01 vs 11 |
| 0687.png | 21080687 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 8, 44, 77 | ASCII6 padding |
| 0764.jpg | 21080764 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 4, 32, 56 | ASCII6 padding |
| 0773.png | 21080773 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 23, 48, 81 | Selector 10 vs 11 |
| 0816.png | 21080816 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 15, 68, 86 | Selector 01 vs 11 |
| 0824.png | 21080824 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 15, 16, 54, 70 | Selector 01 vs 10 |
| 0880.png | 21080880 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 3, 77, 85 | Selector 10 vs 11 |
| 0894.png | 21080894 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 20, 34, 65, 77 | **ASCII7** |
| 0939.jpg | 21080939 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 1, 41, 58 | Selector 00 vs 11 |
| 0984.png | 21080984 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 46, 56, 65 | Selector 01 vs 11 |
| 1005.jpg | 21081005 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 8, 29, 46, 80 | **ASCII7** |

## Run 09

37 detections from 36 sources. TrustMarkID accepted 3.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0042.png | 21090042 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 0, 27, 79 | Integer width |
| 0072.jpg | 21090072 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 19, 20, 30 | ASCII6 padding |
| 0083.jpg | 21090083 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 55, 59, 61 | Selector 10 vs 11 |
| 0119.png | 21090119 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 15, 26, 43 | Selector 00 vs 11 |
| 0142.png | 21090142 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 2, 36, 66, 91 | **ASCII7** |
| 0171.png | 21090171 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 32, 52, 57 | Selector 00 vs 11 |
| 0199.png | 21090199 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 5, 28, 36 | Selector 01 vs 11 |
| 0199.jpg | 21090199 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 34, 45, 88, 91 | Selector 00 vs 10 |
| 0213.jpg | 21090213 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 15, 18, 49 | Selector 01 vs 11 |
| 0215.jpg | 21090215 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 7, 38, 66, 68 | Selector 11 vs 10 |
| 0255.png | 21090255 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 31, 40, 63, 73 | Selector 01 vs 10 |
| 0280.png | 21090280 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 4, 50, 91 | Selector 01 vs 11 |
| 0285.png | 21090285 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 4, 13, 50, 92 | Selector 01 vs 10 |
| 0308.jpg | 21090308 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 1, 19, 47 | Selector 01 vs 11 |
| 0312.png | 21090312 | BCH_3 | 1 | 1 | 2 | 2 | 3 | 42, 78 | Selector 01 vs 11 |
| 0367.png | 21090367 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 33, 72, 89 | Integer width |
| 0388.png | 21090388 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 24, 56, 80 | Selector 01 vs 11 |
| 0421.jpg | 21090421 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 38, 69 | Selector 10 vs 11 |
| 0438.jpg | 21090438 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 12, 31, 37 | Selector 10 vs 11 |
| 0452.jpg | 21090452 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 5, 8, 30 | Selector 01 vs 11 |
| 0477.png | 21090477 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 4, 14, 24, 40 | Selector 11 vs 10 |
| 0483.png | 21090483 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 48, 58, 79 | Selector 01 vs 11 |
| 0492.png | 21090492 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 59, 71, 82 | Selector 01 vs 11 |
| 0496.png | 21090496 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 41, 77, 86 | Selector 01 vs 11 |
| 0538.png | 21090538 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 1, 8, 75, 91 | ASCII6 padding |
| 0560.png | 21090560 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 26, 65 | Selector 00 vs 11 |
| 0650.jpg | 21090650 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 23, 43, 62 | Selector 10 vs 11 |
| 0652.png | 21090652 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 10, 53, 82 | Selector 00 vs 11 |
| 0680.jpg | 21090680 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 11, 74 | **ASCII5** |
| 0738.jpg | 21090738 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 8, 20, 28, 94 | Selector 11 vs 10 |
| 0756.png | 21090756 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 57, 64, 65, 88 | Selector 00 vs 10 |
| 0817.jpg | 21090817 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 47, 59, 62 | **ASCII7** |
| 0834.png | 21090834 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 31, 42, 75 | ASCII6 padding |
| 0842.png | 21090842 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 9, 32 | Selector 00 vs 11 |
| 0878.jpg | 21090878 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 5, 15, 16, 34 | Selector 00 vs 10 |
| 0887.png | 21090887 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 9, 68, 76 | Selector 01 vs 11 |
| 0987.jpg | 21090987 | BCH_4 | 3 | 0 | 3 | 3 | 4 | 25, 57, 63 | Selector 01 vs 10 |

## Run 10

53 detections from 52 sources. TrustMarkID accepted 4.

| File | Seed | Scheme | Payload | ECC | Distance | Corrected | Capacity | Differing positions | Type or first failure |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 0006.jpg | 21100006 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 3, 52, 88 | Integer width |
| 0047.jpg | 21100047 | BCH_4 | 1 | 2 | 3 | 3 | 4 | 11, 68, 88 | Selector 11 vs 10 |
| 0128.jpg | 21100128 | BCH_5 | 1 | 4 | 5 | 5 | 5 | 20, 71, 74, 76, 82 | ASCII7 end bit |
| 0160.png | 21100160 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 19, 34, 37, 66 | Selector 00 vs 10 |
| 0169.png | 21100169 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 42, 64, 79, 94 | Selector 00 vs 10 |
| 0189.jpg | 21100189 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 47, 64 | Selector 01 vs 11 |
| 0200.png | 21100200 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 3, 24, 94 | Selector 01 vs 11 |
| 0217.jpg | 21100217 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 27, 79, 92 | Selector 01 vs 11 |
| 0289.png | 21100289 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 46, 63, 64 | Selector 01 vs 11 |
| 0299.jpg | 21100299 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 19, 66, 89 | Selector 10 vs 11 |
| 0310.jpg | 21100310 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 10, 69 | Selector 01 vs 11 |
| 0329.jpg | 21100329 | BCH_4 | 2 | 1 | 3 | 3 | 4 | 34, 55, 91 | Selector 11 vs 10 |
| 0340.png | 21100340 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 32, 34, 67 | Selector 00 vs 11 |
| 0372.jpg | 21100372 | BCH_5 | 2 | 3 | 5 | 5 | 5 | 39, 59, 71, 82, 84 | Selector 10 vs 01 |
| 0375.png | 21100375 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 30, 43, 78 | Selector 01 vs 11 |
| 0387.png | 21100387 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 13, 45, 60, 75 | ASCII6 padding |
| 0409.png | 21100409 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 34, 35, 79, 87 | Selector 00 vs 10 |
| 0417.jpg | 21100417 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 2, 7, 78, 84 | Selector 00 vs 10 |
| 0442.png | 21100442 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 37, 64, 67 | ASCII6 padding |
| 0456.jpg | 21100456 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 63, 85, 89 | Selector 01 vs 11 |
| 0486.jpg | 21100486 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 24, 42, 80, 93 | Selector 11 vs 10 |
| 0491.png | 21100491 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 51, 90, 91 | **ASCII5** |
| 0499.png | 21100499 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 11, 37, 64 | Selector 00 vs 11 |
| 0500.png | 21100500 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 0, 26, 53, 90 | Selector 11 vs 10 |
| 0534.png | 21100534 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 11, 43, 45, 55 | Selector 01 vs 10 |
| 0536.png | 21100536 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 2, 11, 29, 52 | Selector 01 vs 10 |
| 0543.png | 21100543 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 20, 45, 86, 94 | Selector 01 vs 10 |
| 0573.jpg | 21100573 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 41, 85, 89 | Selector 10 vs 11 |
| 0588.png | 21100588 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 16, 51 | Selector 01 vs 11 |
| 0594.png | 21100594 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 3, 18, 73 | Selector 01 vs 11 |
| 0602.png | 21100602 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 8, 88, 94 | Selector 10 vs 11 |
| 0602.jpg | 21100602 | BCH_4 | 0 | 4 | 4 | 4 | 4 | 68, 70, 74, 78 | Selector 11 vs 10 |
| 0622.png | 21100622 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 14, 48, 54, 91 | Selector 11 vs 10 |
| 0672.png | 21100672 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 8, 28, 72, 81 | Selector 01 vs 10 |
| 0707.png | 21100707 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 35, 44, 94 | Selector 00 vs 11 |
| 0712.png | 21100712 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 14, 70, 94 | Selector 01 vs 11 |
| 0740.png | 21100740 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 11, 46, 81, 86 | Selector 00 vs 10 |
| 0747.png | 21100747 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 0, 22, 57 | ASCII6 padding |
| 0798.jpg | 21100798 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 1, 53, 64, 71 | **ASCII7** |
| 0810.jpg | 21100810 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 10, 56, 67 | Selector 00 vs 11 |
| 0817.png | 21100817 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 10, 19, 64, 90 | Selector 01 vs 10 |
| 0831.jpg | 21100831 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 73, 83, 88 | Selector 01 vs 11 |
| 0839.jpg | 21100839 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 37, 67, 95 | ASCII5 end bit |
| 0840.jpg | 21100840 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 6, 43, 89 | Selector 00 vs 11 |
| 0846.jpg | 21100846 | BCH_3 | 1 | 2 | 3 | 3 | 3 | 55, 87, 88 | Selector 00 vs 11 |
| 0906.png | 21100906 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 8, 49, 65 | Selector 00 vs 11 |
| 0923.png | 21100923 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 49, 69, 87 | ASCII7 end bit |
| 0933.png | 21100933 | BCH_4 | 4 | 0 | 4 | 4 | 4 | 4, 5, 32, 45 | Selector 01 vs 10 |
| 0935.png | 21100935 | BCH_3 | 2 | 1 | 3 | 3 | 3 | 2, 61, 94 | Integer width |
| 0940.png | 21100940 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 5, 26, 52 | Selector 10 vs 11 |
| 0959.jpg | 21100959 | BCH_3 | 3 | 0 | 3 | 3 | 3 | 13, 66, 71 | **ASCII7** |
| 1003.jpg | 21101003 | BCH_4 | 3 | 1 | 4 | 4 | 4 | 50, 55, 60, 95 | Selector 11 vs 10 |
| 1009.jpg | 21101009 | BCH_4 | 2 | 2 | 4 | 4 | 4 | 14, 48, 69, 75 | **ASCII7** |
