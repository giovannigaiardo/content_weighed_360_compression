#!/usr/bin/env python3
import os

from setuptools import setup
from torch.utils.cpp_extension import BuildExtension, CppExtension, CUDAExtension

cxx_args = ["-std=c++17", "-O3"]
nvcc_args = [
    "-D__CUDA_NO_HALF_OPERATORS__",
    "-std=c++17",
    "-gencode",
    "arch=compute_89,code=sm_89",
]

ext_modules = [
    # Core pseudocylindrical / entropy-coding CUDA ops.
    CUDAExtension(
        "PCONV2",
        [
            "./extension/main.cpp",
            "./extension/math_cuda.cu",
            "./extension/projects_cuda.cu",
            "./extension/sphere_slice_cuda.cu",
            "./extension/sphere_uslice_cuda.cu",
            "./extension/pseudo_context_cuda.cu",
            "./extension/pseudo_pad.cu",
            "./extension/pseudo_fill_cuda.cu",
            "./extension/pseudo_entropy_context_cuda.cu",
            "./extension/pseudo_entropy_pad_cuda.cu",
            "./extension/string2class.cc",
            "./extension/pseudo_merge_cuda.cu",
            "./extension/pseudo_split_cuda.cu",
            "./extension/entropy_context_cuda.cu",
            "./extension/acc_grad_cuda.cu",
            "./extension/gaussian_table_cuda.cu",
        ],
        include_dirs=[os.path.abspath("./extension")],
        extra_compile_args={"cxx": cxx_args, "nvcc": nvcc_args},
        libraries=["cublas"],
    ),
    # Arithmetic coder (pure C++, no CUDA).
    CppExtension(
        "coder",
        [
            "./coder/python.cpp",
            "./coder/BitIoStream.cpp",
            "./coder/ArithmeticCoder.cpp",
        ],
        include_dirs=[os.path.abspath("./coder")],
        extra_compile_args={"cxx": cxx_args},
    ),
]

setup(
    ext_modules=ext_modules,
    cmdclass={"build_ext": BuildExtension},
)
