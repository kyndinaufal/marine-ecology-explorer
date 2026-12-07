@echo off
echo Membuat environment Conda untuk proyek Lotka-Volterra WPP712...
conda create -n lotka-wpp712 python=3.11 -y
call conda activate lotka-wpp712
python -m pip install -r requirements.txt
echo.
echo Selesai. Untuk penggunaan berikutnya aktifkan:
echo conda activate lotka-wpp712
pause
