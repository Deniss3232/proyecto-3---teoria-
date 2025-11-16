@echo off
REM Script para ejecutar ejemplos del simulador de Máquinas de Turing
REM Uso: test_all.bat

echo ================================================
echo SIMULADOR DE MAQUINAS DE TURING - SUITE DE PRUEBAS
echo ================================================
echo.

echo [1/3] Ejecutando MT Simple (Prueba Basica)...
echo ================================================
python main.py examples\mt_simple_test.yaml
echo.
echo.

echo [2/3] Ejecutando MT Reconocedora (a^n b^n)...
echo ================================================
python main.py examples\mt_reconocedora.yaml
echo.
echo.

echo [3/3] Ejecutando MT Alteradora (Swap a-b)...
echo ================================================
python main.py examples\mt_alteradora_swap.yaml
echo.
echo.

echo ================================================
echo TODAS LAS PRUEBAS COMPLETADAS
echo ================================================
pause
