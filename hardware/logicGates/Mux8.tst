load Mux8.hdl,
output-file Mux8.out,
compare-to Mux8.cmp,
output-list a%B3.8.3 b%B3.8.3 sel%B3.1.3 out%B3.8.3;

set a %B00000000, set b %B00000000, set sel %B0, eval, output;
set a %B00000000, set b %B00000000, set sel %B1, eval, output;
set a %B11111111, set b %B11111111, set sel %B0, eval, output;
set a %B11111111, set b %B11111111, set sel %B1, eval, output;
set a %B10101010, set b %B01010101, set sel %B0, eval, output;
set a %B10101010, set b %B01010101, set sel %B1, eval, output;
set a %B01010101, set b %B10101010, set sel %B0, eval, output;
set a %B01010101, set b %B10101010, set sel %B1, eval, output;
set a %B00001111, set b %B11110000, set sel %B0, eval, output;
set a %B00001111, set b %B11110000, set sel %B1, eval, output;
set a %B00000001, set b %B10000000, set sel %B0, eval, output;
set a %B00000001, set b %B10000000, set sel %B1, eval, output;
set a %B11111111, set b %B00000000, set sel %B0, eval, output;
set a %B11111111, set b %B00000000, set sel %B1, eval, output;
set a %B00000000, set b %B11111111, set sel %B0, eval, output;
set a %B00000000, set b %B11111111, set sel %B1, eval, output;
set a %B00111100, set b %B11000011, set sel %B0, eval, output;
set a %B00111100, set b %B11000011, set sel %B1, eval, output;
