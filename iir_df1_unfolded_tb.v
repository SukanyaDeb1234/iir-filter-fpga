`timescale 1ns / 1ps

module iir_df1_unfolded_tb;

    // --------------------------------------------------
    // Clock and reset
    // --------------------------------------------------
    reg clk;
    reg rst;

    // --------------------------------------------------
    // Two-sample input
    // --------------------------------------------------
    reg signed [15:0] x0_in;
    reg signed [15:0] x1_in;
    reg               valid_in;

    // --------------------------------------------------
    // DUT outputs
    // --------------------------------------------------
    wire signed [15:0] y0_out;
    wire signed [15:0] y1_out;
    wire               valid_out;

    // --------------------------------------------------
    // DUT
    // --------------------------------------------------
    iir_df1_pipelined dut (
        .clk       (clk),
        .rst       (rst),
        .valid_in  (valid_in),
        .x0_in     (x0_in),
        .x1_in     (x1_in),
        .valid_out (valid_out),
        .y0_out    (y0_out),
        .y1_out    (y1_out)
    );

    // --------------------------------------------------
    // 100 MHz clock
    // --------------------------------------------------
    initial begin
        clk = 1'b0;
        forever #5 clk = ~clk;
    end

    // --------------------------------------------------
    // Memories
    // --------------------------------------------------
    reg signed [15:0] input_vectors    [0:999];
    reg signed [15:0] expected_vectors [0:999];

    integer i;
    integer errors;

    // --------------------------------------------------
    // Test
    // --------------------------------------------------
    initial begin

        $readmemh("input_vectors.mem", input_vectors);
        $readmemh("expected_df1_unfolded.mem", expected_vectors);

        errors = 0;

        x0_in    = 16'sd0;
        x1_in    = 16'sd0;
        valid_in = 1'b0;
        rst      = 1'b1;

        // Reset for two clock cycles
        repeat (2) @(posedge clk);

        rst = 1'b0;

        // --------------------------------------------------
        // 500 transactions
        // Each transaction processes two samples
        // --------------------------------------------------
        for (i = 0; i < 1000; i = i + 2) begin

            // Put inputs on the negative edge
            @(negedge clk);

            x0_in    = input_vectors[i];
            x1_in    = input_vectors[i + 1];
            valid_in = 1'b1;

            // DUT captures the pair here
            @(posedge clk);
            #1;

            // ------------------------------------------------
            // Check output in THIS cycle
            // ------------------------------------------------
            if (!valid_out) begin

                $display(
                    "ERROR: valid_out missing at sample pair %0d",
                    i
                );

                errors = errors + 1;

            end
            else begin

                if (y0_out !== expected_vectors[i]) begin

                    $display(
                        "ERROR Y0: sample=%0d expected=%0d actual=%0d",
                        i,
                        expected_vectors[i],
                        y0_out
                    );

                    errors = errors + 1;
                end

                if (y1_out !== expected_vectors[i + 1]) begin

                    $display(
                        "ERROR Y1: sample=%0d expected=%0d actual=%0d",
                        i + 1,
                        expected_vectors[i + 1],
                        y1_out
                    );

                    errors = errors + 1;
                end

            end

            // Remove valid AFTER checking the output
            @(negedge clk);
            valid_in = 1'b0;

        end

        // --------------------------------------------------
        // Final result
        // --------------------------------------------------
        $display("----------------------------------------");

        if (errors == 0) begin

            $display(
                "PASS: Unfolded DF-I - All 1000 samples matched!"
            );

        end
        else begin

            $display(
                "FAIL: Unfolded DF-I - %0d mismatches.",
                errors
            );

        end

        $display("----------------------------------------");

        $finish;

    end

endmodule