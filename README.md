PS C:\Users\bir\Documents\Dell\bharti files> python -u "c:\Users\bir\Documents\Dell\bharti files\numpy_array_analyzer.py"
python -u "c:\Users\bir\Documents\Dell\bharti files\numpy_array_analyzer.py"
Traceback (most recent call last):
  File "c:\Users\bir\Documents\Dell\bharti files\numpy_array_analyzer.py", line 3, in <module>
    n = int(input().strip())
ValueError: invalid literal for int() with base 10: 'python -u "c:\\Users\\bir\\Documents\\Dell\\bharti files\\numpy_array_analyzer.py"'
PS C:\Users\bir\Documents\Dell\bharti files> python numpy_array_analyzer.py
5
-10 0 5 -2 8
Max: 8
Min: -10
Mean: 0.20
Elements at odd indices (1, 3, 5, ...): [ 0. -2.]
Array after adding 5: [-5.  5. 10.  3. 13.]
PS C:\Users\bir\Documents\Dell\bharti files>  python numpy_array_analyzer.py
4
10 20 30 40
Max: 40
Min: 10
Mean: 25.00
Elements at odd indices (1, 3, 5, ...): [20. 40.]
Array after adding 5: [15. 25. 35. 45.]
PS C:\Users\bir\Documents\Dell\bharti files>  python numpy_array_analyzer.py
6
3 9 -4 0 12 7
Max: 12
Min: -4
Mean: 4.50
Elements at odd indices (1, 3, 5, ...): [9. 0. 7.]
Array after adding 5: [ 8. 14.  1.  5. 17. 12.]
PS C:\Users\bir\Documents\Dell\bharti files> 
