# H2 çok değişkenli (0CK)

## Aşamalı LDA (Wilks; giriş p<0,05, çıkış p>0,10)

- + hacimK_sol F=233.86 p=1e-41 Wilks=0.6257
- + OW_sol F=18.99 p=1.7e-05 Wilks=0.5967
- + kal_sup_sol F=8.03 p=0.0048 Wilks=0.5846
- + kal_inf_sol F=11.51 p=0.00076 Wilks=0.5678
- + APalan_sol F=8.20 p=0.0044 Wilks=0.5560
- + OH_sag F=5.28 p=0.022 Wilks=0.5485

Seçilen: ['hacimK_sol', 'OW_sol', 'kal_sup_sol', 'kal_inf_sol', 'APalan_sol', 'OH_sag']; Wilks lambda 0.5485

Ham katsayılar: hacimK_sol 0.2991, OW_sol 0.3013, kal_sup_sol -0.6398, kal_inf_sol 1.4135, APalan_sol -0.0061, OH_sag 0.1458; sabit -19.5064

Grup merkezleri: E 0.907, K -0.903; kesim 0.002 (D > kesim → erkek)

Box M 60.6, p=1.47e-05; VIF [1.79, 2.93, 1.14, 1.06, 5.15, 3.41]

LOO: {'LOO': np.float64(80.9), 'E': np.float64(79.6), 'K': np.float64(82.2), 'kesin_oran': np.float64(24.9), 'kesin_dogru': np.float64(96.9)}

## İkili lojistik regresyon (ileri aşamalı, Wald; 1 = erkek)

|              |        B |     SE |      p |      OR |   OR_alt |   OR_ust |
|:-------------|---------:|-------:|-------:|--------:|---------:|---------:|
| const        | -41.1301 | 6.2088 | 0      |  0      |   0      |   0      |
| hacimK_sol   |   0.4497 | 0.0819 | 0      |  1.5678 |   1.3352 |   1.8409 |
| OW_sol       |   0.5196 | 0.1126 | 0      |  1.6814 |   1.3483 |   2.0968 |
| kal_sup_sol  |  -1.123  | 0.3684 | 0.0023 |  0.3253 |   0.158  |   0.6697 |
| kal_inf_sol  |   2.492  | 0.7477 | 0.0009 | 12.0856 |   2.7913 |  52.3277 |
| APalan_sol   |  -0.0107 | 0.0035 | 0.002  |  0.9893 |   0.9826 |   0.9961 |
| OH_sag       |   0.3163 | 0.1294 | 0.0145 |  1.3721 |   1.0646 |   1.7683 |
| derinlik_sag |   0.1627 | 0.0788 | 0.0389 |  1.1766 |   1.0083 |   1.3731 |

LOO: {'LOO': np.float64(81.4), 'E': np.float64(81.1), 'K': np.float64(81.7), 'kesin_oran': np.float64(22.4), 'kesin_dogru': np.float64(98.9)}
