module parent (
    input wire clk,
    input wire start,
    input wire rst_n,
    output wire done,
    output wire [9:0] result
);
    wire [7:0] status;
    localparam signed [3:0] query = 4'sd3;
    localparam signed [3:0] key = -4'sd2;

    tt_um_ranveerlabs_morphatn dut (
        .clk(clk),
        .uio_in({7'b0,start}),
        .ui_in({key,query}),
        .rst_n(rst_n),
        .uo_out(result[7:0]),
        .uio_out(status)
    );

    assign done = status[4];
    assign result[9:8] = status[2:1];

endmodule
