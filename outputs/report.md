# SpectroMind — Prediction Report

- Total files: **11**
- Clusters: [0, 1]

## Counts per cluster

```
 cluster  count
       0      9
       1      2
```

## Cluster prototypes (medians of features)

(See `outputs/cluster_prototypes.csv` for the full table.)

## Low-confidence predictions

```
          file_id  cluster_pred  confidence  low_confidence  wavenumber1  wavenumber2  wavenumber3  intensity1  intensity2  intensity3                                cluster_name
    1-Butanol.jdx             1      0.6350            True       2930.0       1050.0       1370.0      5524.0      2294.3      1115.3 Cluster 1 (e.g., nitro / hetero-functional)
Benzene-Nitro.jdx             1      0.6625            True       1490.0        770.0       1290.0      1909.7       990.7       630.1 Cluster 1 (e.g., nitro / hetero-functional)
```

## Sample predictions

```
                 file_id  cluster_pred  confidence  low_confidence  wavenumber1  wavenumber2  wavenumber3  intensity1  intensity2  intensity3                                cluster_name
           1-Butanol.jdx             1      0.6350            True       2930.0       1050.0       1370.0      5524.0      2294.3      1115.3 Cluster 1 (e.g., nitro / hetero-functional)
      Benzene-Chloro.jdx             0      0.9850           False        490.0        550.0       3390.0         1.0         0.9         0.9 Cluster 0 (e.g., hydrocarbon/aromatic-like)
       Benzene-Nitro.jdx             1      0.6625            True       1490.0        770.0       1290.0      1909.7       990.7       630.1 Cluster 1 (e.g., nitro / hetero-functional)
        Benzoic-Acid.jdx             0      0.9650           False       3617.9       3535.5       3763.8         1.0         1.0         1.0 Cluster 0 (e.g., hydrocarbon/aromatic-like)
Carbon-Tetrachloride.jdx             0      0.9800           False        832.0        942.0       1177.0         0.9         0.9         0.9 Cluster 0 (e.g., hydrocarbon/aromatic-like)
         Cyclohexane.jdx             0      0.9850           False       2115.0       1506.1       1480.0         0.9         0.9         0.9 Cluster 0 (e.g., hydrocarbon/aromatic-like)
            Limonene.jdx             0      0.9825           False        662.0        612.0        732.0         1.0         1.0         1.0 Cluster 0 (e.g., hydrocarbon/aromatic-like)
  Methylene-Chloride.jdx             0      0.9950           False       1228.0       1308.0        798.0         0.9         0.9         0.9 Cluster 0 (e.g., hydrocarbon/aromatic-like)
          Napthalene.jdx             0      1.0000           False       1053.9       2352.7       1470.9         1.0         1.0         1.0 Cluster 0 (e.g., hydrocarbon/aromatic-like)
    Trichloromethane.jdx             0      0.9950           False        539.5       2033.9       2568.2         1.0         1.0         1.0 Cluster 0 (e.g., hydrocarbon/aromatic-like)
```