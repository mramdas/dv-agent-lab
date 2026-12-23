// Reference assertion for the full flag.

module fifo_sva (
  input logic clk,
  input logic rst_n,
  input logic full,
  input logic [3:0] count
);
  a_full: assert property (@(posedge clk) disable iff (!rst_n) full == (count == 4'd8));
  c_full: cover property (@(posedge clk) disable iff (!rst_n) full);
endmodule
