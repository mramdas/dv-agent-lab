// Synchronous FIFO used by every live lab.
// 8 entries, 8-bit data, one clock.
//
// Planted RTL bug, enabled only with +define+BUG_FULL_LATE:
// full is reported one entry late, so a write into a full FIFO is accepted.

module sync_fifo #(
  parameter int DEPTH = 8,
  parameter int WIDTH = 8
) (
  input  logic             clk,
  input  logic             rst_n,
  input  logic             wr_en,
  input  logic [WIDTH-1:0] wdata,
  input  logic             rd_en,
  output logic [WIDTH-1:0] rdata,
  output logic             full,
  output logic             empty,
  output logic [3:0]       count
);
  logic [WIDTH-1:0] mem [DEPTH];
  logic [2:0] wr_ptr;
  logic [2:0] rd_ptr;
  logic [3:0] used;

  logic do_wr;
  logic do_rd;

  assign empty = (used == 4'd0);
`ifdef BUG_FULL_LATE
  assign full = (used == 4'(DEPTH + 1));
`else
  assign full = (used == 4'(DEPTH));
`endif
  assign count = used;

  assign do_rd = rd_en && !empty;
  // Spec gap: simultaneous read and write while full is unspecified.
  // This RTL accepts the read and drops the write.
  assign do_wr = wr_en && !full;

  always_ff @(posedge clk) begin
    if (!rst_n) begin
      wr_ptr <= 3'd0;
      rd_ptr <= 3'd0;
      used   <= 4'd0;
      rdata  <= '0;
    end else begin
      if (do_wr) begin
        mem[wr_ptr] <= wdata;
        wr_ptr <= wr_ptr + 3'd1;
      end
      if (do_rd) begin
        rdata  <= mem[rd_ptr];
        rd_ptr <= rd_ptr + 3'd1;
      end
      case ({do_wr, do_rd})
        2'b10: used <= used + 4'd1;
        2'b01: used <= used - 4'd1;
        default: used <= used;
      endcase
    end
  end
endmodule
