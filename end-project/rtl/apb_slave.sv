// Small APB slave for the end project.
// Four 32-bit registers.
// Planted bug with +define+BUG_APB_SLVERR: an illegal address does not raise PSLVERR.

module apb_slave (
  input  logic        pclk,
  input  logic        presetn,
  input  logic        psel,
  input  logic        penable,
  input  logic        pwrite,
  input  logic [7:0]  paddr,
  input  logic [31:0] pwdata,
  output logic [31:0] prdata,
  output logic        pready,
  output logic        pslverr
);
  logic [31:0] regs [4];
  logic access;
  logic legal;

  assign access = psel && penable;
  assign legal = (paddr[7:4] == 4'h0);
  assign pready = 1'b1;

`ifdef BUG_APB_SLVERR
  assign pslverr = 1'b0;
`else
  assign pslverr = access && !legal;
`endif

  always_comb begin
    prdata = 32'h0;
    if (access && !pwrite && legal)
      prdata = regs[paddr[3:2]];
  end

  always_ff @(posedge pclk) begin
    if (!presetn) begin
      for (int i = 0; i < 4; i++)
        regs[i] <= 32'h0;
    end else if (access && pwrite && legal) begin
      regs[paddr[3:2]] <= pwdata;
    end
  end
endmodule
