# District profiles

Each district has equal weight. Divide the seven emergency categories by total emergency calls, then take square roots. This makes Euclidean distance proportional to Hellinger distance and reduces the influence of common categories. Size, name and location are excluded.

For each k, keep the lowest within-group sum of squares across 200 seeded K-means++ starts (seed 1122). Select the highest mean silhouette, which measures separation on these same districts. Values near zero indicate overlapping groups.

| Groups | Sizes, smallest first | Sum of squares | Mean silhouette |
| ---: | --- | ---: | ---: |
| 2 | 18, 19 | 0.19359 | 0.409 |
| 3 | 9, 10, 18 | 0.13767 | 0.311 |
| 4 | 3, 5, 14, 15 | 0.09863 | 0.355 |
| 5 | 3, 4, 6, 12, 12 | 0.07472 | 0.369 |

Selected **2 groups**. Group numbers increase with the average road accident share. Narowal belongs to group 1.

| Group | Districts | Mean medical share | Mean road share |
| ---: | ---: | ---: | ---: |
| 1 | 19 | 65.71% | 19.13% |
| 2 | 18 | 53.28% | 31.08% |

## Nearest profiles to Narowal

Hellinger distance ranges from 0 (identical shares) to 1 (no overlap). A district near a group boundary can be close to a member of another group. These are statistical comparisons, not geographic distances.

| District as reported | Distance | Group |
| --- | ---: | ---: |
| Jehlum | 0.0257 | 1 |
| Chakwal | 0.0271 | 2 |
| Layyah | 0.0389 | 1 |
| Nankana Sahib | 0.0394 | 2 |
| Pakpattan | 0.0401 | 2 |

## Sensitivity

Using raw shares instead of square roots changed group membership relative to Narowal for **1 of 36** other districts. Treat the grouping as exploratory. Reporting differences can also affect similarity.

## Group membership

- **1** — Attock, Bahawalnagar, Bahawalpur, Bhakkar, D.G. Khan, Jehlum, Jhang, Khushab, Layyah, Lodhran, Mianwali, Murree, Muzaffargarh, Narowal, Rahim Yar Khan, Rajanpur, Sahiwal, Sargodha, Toba Tek Singh
- **2** — Chakwal, Chiniot, Faisalabad, Gujranawala, Gujrat, Hafizabad, Kasur, Khanewal, Lahore, M.B. Din, Multan, Nankana Sahib, Okara, Pakpattan, Rawalpindi, Sheikhupura, Sialkot, Vehari
