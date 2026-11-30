### Course exercise data (if you miss Class 1)

During the first class, we will download the data we will use throughout the course together. If you were unable to attend the first class, here is what you need to do.

#### a. If you have access to UC3

**From UC3 (Class 1):** copy shared course data to your machine.

```bash
cd processed_data/
scp -r YOUR_USERNAME@uc3.scc.kit.edu:/pfs/work9/workspace/scratch/fr_ad1149-coding-course/processed_data/ .
```

Replace `YOUR_USERNAME` with your bwUniCluster username (e.g. `fr_ab1234`). You need to be on the **Uni-Freiburg network or VPN** for UC3.

#### b. If you don't have access to UC3

Copy the contents of the `processed_data` folder from our shared drive to your working directory:

```
un042rd01/01_General/02_Central_infrastructure/SES_ModelLab/coding-course/processed_data
```

#### c. If you don't have access to the shared drive

All the data files are already in this folder, except the gridded temperature file used in Class 5a (3.4 GB). Download it from [Zenodo](https://doi.org/10.5281/zenodo.24686603):

```bash
cd processed_data/
curl -L -o pred_temperature_C_2024_01_wgs84.nc "https://zenodo.org/records/24686603/files/pred_temperature_C_2024_01_wgs84.nc?download=1"
```
