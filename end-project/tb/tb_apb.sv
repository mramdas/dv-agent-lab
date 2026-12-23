`timescale 1ns/1ps

module tb_apb;
  logic        pclk;
  logic        presetn;
  logic        psel;
  logic        penable;
  logic        pwrite;
  logic [7:0]  paddr;
  logic [31:0] pwdata;
  logic [31:0] prdata;
  logic        pready;
  logic        pslverr;

  apb_slave dut (.*);

  initial pclk = 1'b0;
  always #5 pclk = ~pclk;

  int errors;

  task automatic fail(input string msg);
    errors++;
    $display("UVM_ERROR tb_apb.sv @ %0t: %s", $time, msg);
  endtask

  task automatic transfer(input logic write, input logic [7:0] addr, input logic [31:0] data, input logic [31:0] exp_data, input logic exp_err);
    @(negedge pclk);
    psel = 1'b1;
    penable = 1'b0;
    pwrite = write;
    paddr = addr;
    pwdata = data;
    @(negedge pclk);
    penable = 1'b1;
    @(posedge pclk);
    #1;
    if (pready !== 1'b1)
      fail("PREADY was not high in ACCESS");
    if (pslverr !== exp_err)
      fail($sformatf("PSLVERR mismatch exp=%0d act=%0d addr=0x%02h", exp_err, pslverr, addr));
    if (!write && !exp_err && prdata !== exp_data)
      fail($sformatf("PRDATA mismatch exp=0x%08h act=0x%08h", exp_data, prdata));
    @(negedge pclk);
    psel = 1'b0;
    penable = 1'b0;
  endtask

  initial begin
    errors = 0;
    presetn = 1'b0;
    psel = 1'b0;
    penable = 1'b0;
    pwrite = 1'b0;
    paddr = 8'h0;
    pwdata = 32'h0;
    repeat (2) @(posedge pclk);
    @(negedge pclk);
    presetn = 1'b1;

    transfer(1, 8'h00, 32'hA5A5_0001, 32'h0, 0);
    transfer(0, 8'h00, 32'h0, 32'hA5A5_0001, 0);
    transfer(1, 8'h04, 32'h0000_00FF, 32'h0, 0);
    transfer(0, 8'h04, 32'h0, 32'h0000_00FF, 0);
    transfer(0, 8'h10, 32'h0, 32'h0, 1);

    if (errors == 0)
      $display("UVM_INFO tb_apb.sv @ %0t: TEST PASS", $time);
    else
      $display("UVM_ERROR tb_apb.sv @ %0t: TEST FAIL errors=%0d", $time, errors);
    $finish;
  end
endmodule
