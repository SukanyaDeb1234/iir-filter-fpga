`timescale 1ns / 1ps

module iir_df2t_tb;

    // --------------------------------------------------
    // Clock and reset
    // --------------------------------------------------

    reg clk;
    reg rst;

    // --------------------------------------------------
    // DUT input/output
    // --------------------------------------------------

    reg  signed [15:0] x_in;
    wire signed [15:0] y_out;

    // --------------------------------------------------
    // Instantiate DF-II Transposed
    // --------------------------------------------------

    iir_df2t dut (
        .x_in  (x_in),
        .clk   (clk),
        .rst   (rst),
        .y_out (y_out)
    );

    // --------------------------------------------------
    // 100 MHz clock
    // --------------------------------------------------

    initial begin
        clk = 1'b0;
        forever #5 clk = ~clk;
    end

    // --------------------------------------------------
    // Test-vector memories
    // --------------------------------------------------

    reg signed [15:0] input_vectors   [0:999];
    reg signed [15:0] expected_vectors[0:999];

    integer i;
    integer errors;

    // --------------------------------------------------
    // Test procedure
    // --------------------------------------------------

    initial begin

        // Load the same Python-generated vectors
        $readmemh("input_vectors.mem", input_vectors);
        $readmemh("expected_df2t.mem", expected_vectors);

        errors = 0;

        x_in = 16'sd0;
        rst  = 1'b1;

        // Reset for two clock cycles
        #20;

        rst = 1'b0;

        // Apply all 1000 samples
        for (i = 0; i < 1000; i = i + 1) begin

            @(negedge clk);

            x_in = input_vectors[i];

            @(posedge clk);
            #1;

            if (y_out !== expected_vectors[i]) begin

                $display(
                    "ERROR: sample=%0d input=%0d expected=%0d actual=%0d",
                    i,
                    input_vectors[i],
                    expected_vectors[i],
                    y_out
                );

                errors = errors + 1;

            end

        end

        // --------------------------------------------------
        // Final result
        // --------------------------------------------------

        $display("----------------------------------------");

        if (errors == 0) begin
            $display("PASS: DF-II Transposed - All 1000 samples matched!");
        end
        else begin
            $display("FAIL: DF-II Transposed - %0d mismatches.", errors);
        end

        $display("----------------------------------------");

        $finish;

    end

endmodule
