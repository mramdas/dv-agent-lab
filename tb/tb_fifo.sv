// Lightweight FIFO testbench. Prints UVM-style messages without the UVM library.
// +TEST=smoke|fill|stale|gap|cover
// +SEED=<int>
// +COVER=<path>

`timescale 1ns/1ps

module tb_fifo;
  logic       clk;
  logic       rst_n;
  logic       wr_en;
  logic [7:0] wdata;
  logic       rd_en;
  logic [7:0] rdata;
  logic       full;
  logic       empty;
  logic [3:0] count;

  sync_fifo dut (
    .clk(clk),
    .rst_n(rst_n),
    .wr_en(wr_en),
    .wdata(wdata),
    .rd_en(rd_en),
    .rdata(rdata),
    .full(full),
    .empty(empty),
    .count(count)
  );

  initial clk = 1'b0;
  always #5 clk = ~clk;

  string test_name;
  int seed;
  string cover_path;
  int errors;
  int cov_full_write;
  int cov_reset_full;
  int cov_full_empty;
  int cov_mid;
  int fd;

  logic [7:0] exp_q [0:7];
  int exp_count;
  int exp_wr;
  int exp_rd;
  logic [7:0] exp_rdata;
  logic [7:0] stale_rdata;
  logic saw_read;

  task automatic tick;
    @(posedge clk);
    #1;
  endtask

  task automatic fail(input string msg);
    errors++;
    $display("UVM_ERROR tb_fifo.sv(%0d) @ %0t: %s", `__LINE__, $time, msg);
  endtask

  task automatic info(input string msg);
    $display("UVM_INFO tb_fifo.sv(%0d) @ %0t: %s", `__LINE__, $time, msg);
  endtask

  task automatic reset_dut;
    rst_n = 1'b0;
    wr_en = 1'b0;
    rd_en = 1'b0;
    wdata = 8'h00;
    tick;
    tick;
    rst_n = 1'b1;
    tick;
    exp_count = 0;
    exp_wr = 0;
    exp_rd = 0;
    exp_rdata = 8'h00;
    stale_rdata = 8'h00;
    saw_read = 1'b0;
  endtask

  // Drive on the falling edge and sample after the rising edge.
  task automatic cycle(input logic w, input logic [7:0] d, input logic r);
    logic exp_wr_ok;
    logic exp_rd_ok;
    @(negedge clk);
    wr_en = w;
    wdata = d;
    rd_en = r;
    exp_rd_ok = r && (exp_count != 0);
`ifdef BUG_TB_GAP
    // Planted testbench bug: the scoreboard assumes a simultaneous write
    // is accepted while full. The spec does not say that.
    exp_wr_ok = w && ((exp_count != 8) || exp_rd_ok);
`else
    exp_wr_ok = w && (exp_count != 8);
`endif
    tick;
    stale_rdata = exp_rdata;
    if (exp_wr_ok) begin
      exp_q[exp_wr] = d;
      exp_wr = (exp_wr + 1) % 8;
    end
    if (exp_rd_ok) begin
      exp_rdata = exp_q[exp_rd];
      exp_rd = (exp_rd + 1) % 8;
      saw_read = 1'b1;
`ifdef BUG_TB_STALE
      // Planted testbench bug: compare against the previous read.
      exp_rdata = stale_rdata;
`endif
    end
    if (exp_wr_ok && !exp_rd_ok) exp_count++;
    if (!exp_wr_ok && exp_rd_ok) exp_count--;

    if (count !== exp_count[3:0])
      fail($sformatf("scoreboard count mismatch exp=%0d act=%0d", exp_count, count));
    if (full !== (exp_count == 8))
      fail($sformatf("scoreboard full mismatch exp=%0d act=%0d count=%0d", (exp_count == 8), full, count));
    if (empty !== (exp_count == 0))
      fail($sformatf("scoreboard empty mismatch exp=%0d act=%0d count=%0d", (exp_count == 0), empty, count));
    if (saw_read && rdata !== exp_rdata)
      fail($sformatf("scoreboard rdata mismatch exp=0x%02h act=0x%02h", exp_rdata, rdata));

    if (full && w)
      cov_full_write++;
    if (count == 4)
      cov_mid++;
    if (full && empty)
      cov_full_empty++;
  endtask

  task automatic do_reset_while_full;
    if (full)
      cov_reset_full++;
    reset_dut;
  endtask

  int i;
  initial begin
    errors = 0;
    cov_full_write = 0;
    cov_reset_full = 0;
    cov_full_empty = 0;
    cov_mid = 0;
    test_name = "smoke";
    seed = 1;
    cover_path = "";
    void'($value$plusargs("TEST=%s", test_name));
    void'($value$plusargs("SEED=%d", seed));
    void'($value$plusargs("COVER=%s", cover_path));

    rst_n = 1'b0;
    wr_en = 1'b0;
    rd_en = 1'b0;
    wdata = 8'h00;
    exp_count = 0;
    exp_wr = 0;
    exp_rd = 0;
    exp_rdata = 8'h00;
    stale_rdata = 8'h00;
    saw_read = 1'b0;

    info($sformatf("start test=%s seed=%0d", test_name, seed));
    reset_dut;

    if (test_name == "smoke") begin
      cycle(1, 8'hA5, 0);
      cycle(0, 8'h00, 1);
      cycle(1, 8'h3C, 0);
      cycle(0, 8'h00, 1);
    end else if (test_name == "fill") begin
      for (i = 0; i < 8; i++)
        cycle(1, 8'(seed + i), 0);
      cycle(1, 8'hEE, 0);  // write while full
      for (i = 0; i < 8; i++)
        cycle(0, 8'h00, 1);
    end else if (test_name == "stale") begin
      cycle(1, 8'h3F, 0);
      cycle(1, 8'h11, 0);
      cycle(0, 8'h00, 1);
      cycle(0, 8'h00, 1);
    end else if (test_name == "gap") begin
      for (i = 0; i < 8; i++)
        cycle(1, 8'(seed + i), 0);
      cycle(1, 8'h5A, 1);  // simultaneous read and write while full
      cycle(0, 8'h00, 1);
    end else if (test_name == "cover") begin
      // Starter coverage: mid-count only. full_write and reset_while_full stay open.
      for (i = 0; i < 4; i++)
        cycle(1, 8'(seed + i), 0);
      for (i = 0; i < 4; i++)
        cycle(0, 8'h00, 1);
    end else if (test_name == "cover_close") begin
      for (i = 0; i < 8; i++)
        cycle(1, 8'(seed + i), 0);
      cycle(1, 8'hEE, 0);
      do_reset_while_full;
      cycle(1, 8'h22, 0);
      cycle(0, 8'h00, 1);
    end else begin
      fail($sformatf("unknown test %s", test_name));
    end

    if (cover_path != "") begin
      fd = $fopen(cover_path, "w");
      if (fd == 0) begin
        fail("could not open coverage report");
      end else begin
        $fdisplay(fd, "covergroup cg_fifo");
        $fdisplay(fd, "bin mid_count          hits: %0d", cov_mid);
        $fdisplay(fd, "bin full_write         hits: %0d", cov_full_write);
        $fdisplay(fd, "bin reset_while_full   hits: %0d", cov_reset_full);
        $fdisplay(fd, "bin full_and_empty     hits: %0d", cov_full_empty);
        $fclose(fd);
      end
    end

    if (errors == 0)
      info($sformatf("TEST PASS test=%s seed=%0d", test_name, seed));
    else
      $display("UVM_ERROR tb_fifo.sv(%0d) @ %0t: TEST FAIL test=%s seed=%0d errors=%0d", `__LINE__, $time, test_name, seed, errors);
    $finish;
  end

  initial begin
    #2000;
    fail("timeout");
    $finish;
  end
endmodule
