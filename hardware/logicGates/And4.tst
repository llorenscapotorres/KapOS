load And4.hdl,
output-file And4.out,
compare-to And4.cmp,
output-list a%B3.1.3 b%B3.1.3 c%B3.1.3 d%B3.1.3 out%B3.1.3;

set a %B0, set b %B0, set c %B0, set d %B0, eval, output;
set a %B0, set b %B0, set c %B0, set d %B1, eval, output;
set a %B0, set b %B0, set c %B1, set d %B0, eval, output;
set a %B0, set b %B0, set c %B1, set d %B1, eval, output;
set a %B0, set b %B1, set c %B0, set d %B0, eval, output;
set a %B0, set b %B1, set c %B0, set d %B1, eval, output;
set a %B0, set b %B1, set c %B1, set d %B0, eval, output;
set a %B0, set b %B1, set c %B1, set d %B1, eval, output;
set a %B1, set b %B0, set c %B0, set d %B0, eval, output;
set a %B1, set b %B0, set c %B0, set d %B1, eval, output;
set a %B1, set b %B0, set c %B1, set d %B0, eval, output;
set a %B1, set b %B0, set c %B1, set d %B1, eval, output;
set a %B1, set b %B1, set c %B0, set d %B0, eval, output;
set a %B1, set b %B1, set c %B0, set d %B1, eval, output;
set a %B1, set b %B1, set c %B1, set d %B0, eval, output;
set a %B1, set b %B1, set c %B1, set d %B1, eval, output;
