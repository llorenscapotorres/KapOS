load Not8.hdl,
output-file Not8.out,
compare-to Not8.cmp,
output-list in%B3.8.3 out%B3.8.3;

set in %B00000000, eval, output;
set in %B11111111, eval, output;
set in %B10101010, eval, output;
set in %B01010101, eval, output;
set in %B00001111, eval, output;
set in %B11110000, eval, output;
set in %B00000001, eval, output;
set in %B10000000, eval, output;
set in %B00111100, eval, output;
set in %B11000011, eval, output;
