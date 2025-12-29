# Quick Start Guide

## Download and Track Dataset with DVC

### Method 1: Automated Setup (Recommended)

```bash
# Install dependencies
pip install -r requirements.txt

# Set your Roboflow API key (get it from https://roboflow.com)
export ROBOFLOW_API_KEY='your-api-key-here'

# Run the setup script
./setup.sh
```

### Method 2: Manual Steps

1. **Download the dataset:**
   ```bash
   python download_dataset.py
   ```
   Or manually download from: https://universe.roboflow.com/roboflow-jvuqo/football-players-detection-3zvbc/dataset/1
   and extract to `data/football-players-detection/`

2. **Add to DVC:**
   ```bash
   dvc add data/football-players-detection
   ```

3. **Commit to Git:**
   ```bash
   git add data/football-players-detection.dvc .gitignore
   git commit -m "Add dataset with DVC"
   ```

## Verify Setup

```bash
# Check DVC status
dvc status

# List tracked files
dvc list data/

# Show dataset info
dvc metrics show
```

## Next Steps

- Set up remote storage (S3, GCS, Azure, etc.) for collaboration
- Use `dvc pull` to download dataset on other machines
- Use `dvc push` to upload dataset to remote storage

