load Mux4Way8.hdl,
output-file Mux4Way8.out,
compare-to Mux4Way8.cmp,
output-list a%B3.8.3 b%B3.8.3 c%B3.8.3 d%B3.8.3 sel%B3.2.3 out%B3.8.3;

set a %B00000000, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B00, eval, output;
set a %B00000000, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B01, eval, output;
set a %B00000000, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B10, eval, output;
set a %B00000000, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B11, eval, output;
set a %B11111111, set b %B11111111, set c %B11111111, set d %B11111111, set sel %B00, eval, output;
set a %B11111111, set b %B11111111, set c %B11111111, set d %B11111111, set sel %B01, eval, output;
set a %B11111111, set b %B11111111, set c %B11111111, set d %B11111111, set sel %B10, eval, output;
set a %B11111111, set b %B11111111, set c %B11111111, set d %B11111111, set sel %B11, eval, output;
set a %B00010001, set b %B00100010, set c %B01000100, set d %B10001000, set sel %B00, eval, output;
set a %B00010001, set b %B00100010, set c %B01000100, set d %B10001000, set sel %B01, eval, output;
set a %B00010001, set b %B00100010, set c %B01000100, set d %B10001000, set sel %B10, eval, output;
set a %B00010001, set b %B00100010, set c %B01000100, set d %B10001000, set sel %B11, eval, output;
set a %B10001000, set b %B01000100, set c %B00100010, set d %B00010001, set sel %B00, eval, output;
set a %B10001000, set b %B01000100, set c %B00100010, set d %B00010001, set sel %B01, eval, output;
set a %B10001000, set b %B01000100, set c %B00100010, set d %B00010001, set sel %B10, eval, output;
set a %B10001000, set b %B01000100, set c %B00100010, set d %B00010001, set sel %B11, eval, output;
set a %B10101010, set b %B01010101, set c %B11110000, set d %B00001111, set sel %B00, eval, output;
set a %B10101010, set b %B01010101, set c %B11110000, set d %B00001111, set sel %B01, eval, output;
set a %B10101010, set b %B01010101, set c %B11110000, set d %B00001111, set sel %B10, eval, output;
set a %B10101010, set b %B01010101, set c %B11110000, set d %B00001111, set sel %B11, eval, output;
set a %B00000001, set b %B00000010, set c %B00000100, set d %B00001000, set sel %B00, eval, output;
set a %B00000001, set b %B00000010, set c %B00000100, set d %B00001000, set sel %B01, eval, output;
set a %B00000001, set b %B00000010, set c %B00000100, set d %B00001000, set sel %B10, eval, output;
set a %B00000001, set b %B00000010, set c %B00000100, set d %B00001000, set sel %B11, eval, output;
set a %B11111111, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B00, eval, output;
set a %B11111111, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B01, eval, output;
set a %B11111111, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B10, eval, output;
set a %B11111111, set b %B00000000, set c %B00000000, set d %B00000000, set sel %B11, eval, output;
set a %B00000000, set b %B11111111, set c %B00000000, set d %B00000000, set sel %B00, eval, output;
set a %B00000000, set b %B11111111, set c %B00000000, set d %B00000000, set sel %B01, eval, output;
set a %B00000000, set b %B11111111, set c %B00000000, set d %B00000000, set sel %B10, eval, output;
set a %B00000000, set b %B11111111, set c %B00000000, set d %B00000000, set sel %B11, eval, output;
set a %B00000000, set b %B00000000, set c %B11111111, set d %B00000000, set sel %B00, eval, output;
set a %B00000000, set b %B00000000, set c %B11111111, set d %B00000000, set sel %B01, eval, output;
set a %B00000000, set b %B00000000, set c %B11111111, set d %B00000000, set sel %B10, eval, output;
set a %B00000000, set b %B00000000, set c %B11111111, set d %B00000000, set sel %B11, eval, output;
set a %B00000000, set b %B00000000, set c %B00000000, set d %B11111111, set sel %B00, eval, output;
set a %B00000000, set b %B00000000, set c %B00000000, set d %B11111111, set sel %B01, eval, output;
set a %B00000000, set b %B00000000, set c %B00000000, set d %B11111111, set sel %B10, eval, output;
set a %B00000000, set b %B00000000, set c %B00000000, set d %B11111111, set sel %B11, eval, output;
