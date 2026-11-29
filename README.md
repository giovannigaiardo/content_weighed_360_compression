Codes for "Learning Content-Weighted Pseudocylindrical Representation for 360-degree Image Compression"

This fork is trimmed to **inference only**: load pretrained weights and run `test/codec.py`.

## Requirements
- A Linux host with an NVIDIA CUDA GPU (the `PCONV2` extension is CUDA-only).
- [uv](https://docs.astral.sh/uv/) for environment/build management.

Runtime dependencies (torch, numpy, opencv, compressai, scipy) are declared in
`pyproject.toml`. The CUDA extension `PCONV2` (from `extension/`) and the C++
arithmetic coder `coder` (from `coder/`) are both compiled by the root `setup.py`
during the editable install.

## Install
```
uv sync            # resolve + install runtime deps (CUDA torch on Linux)
uv pip install -e .  # compile the PCONV2 (CUDA) and coder (C++) extensions
```

## Pretrained weights
Download from the link in `save_models/pretrained_models.txt` and point
`mse_model_dir` / `ssim_model_dir` at the top of `test/codec.py` to the folders
holding the `.pth.tar` files.

## Running the codec for 360-degree images
Run from inside `test/` (the scripts use flat imports):
```
cd test
```
* Encoding:
 	* `uv run codec.py --enc --img-file image_names.txt --code-file code_names.txt --model-idx 3 --ssim`
 	* `uv run codec.py --enc --img-list a.png b.png --code-list code_a code_b --model-idx 3 --ssim`
* Decoding:
 	* `uv run codec.py --dec --out-file decoded_image_names.txt --code-file code_names.txt --model-idx 3 --ssim`
 	* `uv run codec.py --dec --out-list a_dec.png b_dec.png --code-list code_a code_b --model-idx 3 --ssim`
* Testing (decode and evaluate performance):
 	* `uv run codec.py --test --img-file source_image_names.txt --code-file code_names.txt --model-idx 3 --ssim`
 	* `uv run codec.py --test --img-list a.png b.png --code-list code_a code_b --model-idx 3 --ssim`
