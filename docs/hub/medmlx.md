# Using MedMLX with Hugging Face

[MedMLX](https://medmlx.org/) runs medical imaging models on Macs with Apple silicon. You can segment anatomical structures, detect lung nodules, register scans, extract features, generate synthetic CT and MRI volumes, or ask questions about a scan.

<video controls autoplay muted loop playsinline width="100%" aria-label="SynthSeg brain regions, TotalSegmentator anatomy, MuscleMap muscles and radiomic feature maps" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/refs%2Fpr%2F696/hub/medmlx-gallery.mp4"></video>

<p align="center"><a href="https://huggingface.co/MedMLX/synthseg-mlx">SynthSeg</a> · <a href="https://huggingface.co/MedMLX/totalsegmentator-mlx">TotalSegmentator</a> · <a href="https://huggingface.co/MedMLX/musclemap-mlx">MuscleMap</a> · <a href="https://medmlx.org/models/mlxradiomics/">Radiomics</a></p>

## Explore MedMLX on the Hub

Browse the [MedMLX model repositories](https://huggingface.co/MedMLX) for weights, licenses and examples. Pass a model or workflow name to `medmlx.run`. MedMLX downloads the weights it needs from the Hub on first use and caches them on your Mac.

## Extract radiomic features from a CT scan

Use Python 3.13 or 3.14. Save the [sample CT](https://raw.githubusercontent.com/wasserth/TotalSegmentator/d89e47f73d24f5fba732a715aeb6fdc0ae34526b/tests/reference_files/example_ct_sm.nii.gz) as `ct.nii.gz` in a new folder.

```bash
pip install "medmlx[segment,vision]"
medmlx run segment-radiomics \
  image_path=ct.nii.gz structure=liver \
  output_dir=liver-radiomics
```

[TotalSegmentator](https://huggingface.co/MedMLX/totalsegmentator-mlx) labels the liver. [MLX Radiomics](https://medmlx.org/models/mlxradiomics/) then measures intensity and texture inside the mask. The workflow saves the liver mask as `mask.nii.gz` and writes 93 radiomic features to `features.csv` and `features.json`.

## Review lung nodule candidates with NV-Reason-CT

[RetinaNet](https://huggingface.co/MedMLX/retinanet-lung-nodule-mlx) detects potential lung nodules. [NV-Reason-CT](https://huggingface.co/MedMLX/mlx-reason-ct-bf16) selects candidates for [MedSAM2](https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx) to segment. MedMLX measures the masks in the original scan coordinates.

Save a 3D chest CT in Hounsfield units as `chest.nii.gz`. Check that the NIfTI header records voxel spacing in millimeters.

```bash
pip install "medmlx[reason-tools]"
```

```python
import medmlx

result = medmlx.run(
    "reason-ct-tools",
    image_path="chest.nii.gz",
    output_dir="nodules",
)
print(result.outputs["report"])
```

<figure>
  <video controls autoplay muted loop playsinline width="100%" aria-label="NV-Reason-CT token attention and a MedSAM2 lung nodule mask on the same CT" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/refs%2Fpr%2F696/hub/medmlx-reason-ct.mp4"></video>
  <figcaption>The blue overlay shows how NV-Reason-CT’s attention changes as it generates each token. The gold overlay shows a MedSAM2 segmentation from a separate run on the same <a href="https://zenodo.org/records/3723295">LUNA16</a> scan. Attention alone cannot explain a prediction.</figcaption>
</figure>

Open `nodules/report.txt` for the detection scores, mask volumes and volume-equivalent diameters. Review each mask against the CT. A detection score alone does not establish a diagnosis.

[Model catalog](https://medmlx.org/models/) · [Python API](https://medmlx.org/python/) · [NV-Reason-CT workflow](https://github.com/MedMLX/medmlx/blob/main/docs/reason-ct-tools.md) · [Image credits](https://medmlx.org/assets/hero/credits)
