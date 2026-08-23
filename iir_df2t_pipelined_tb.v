`timescale 1ns / 1ps

module iir_df2t_pipelined_tb;

    // ============================================================
    // Clock and reset
    // ============================================================

    reg clk;
    reg rst;

    // ============================================================
    // DUT input interface
    // Two samples are supplied per transaction
    // ============================================================

    reg signed [15:0] x0_in;
    reg signed [15:0] x1_in;
    reg               valid_in;

    // ============================================================
    // DUT output interface
    // ============================================================

    wire signed [15:0] y0_out;
    wire signed [15:0] y1_out;
    wire               valid_out;

    // ============================================================
    // Instantiate DUT
    // ============================================================

    iir_df2t_pipelined dut (
        .clk       (clk),
        .rst       (rst),
        .valid_in  (valid_in),
        .x0_in     (x0_in),
        .x1_in     (x1_in),
        .valid_out (valid_out),
        .y0_out    (y0_out),
        .y1_out    (y1_out)
    );

    // ============================================================
    // 100 MHz clock
    // Period = 10 ns
    // ============================================================

    initial begin
        clk = 1'b0;
        forever #5 clk = ~clk;
    end

    // ============================================================
    // Test-vector memories
    //
    // input_vectors.mem:
    //       1000 input samples
    //
    // expected_df2t_unfolded.mem:
    //       1000 expected output samples
    // ============================================================

    reg signed [15:0] input_vectors    [0:999];
    reg signed [15:0] expected_vectors [0:999];

    integer i;
    integer errors;

    // ============================================================
    // Main test
    // ============================================================

    initial begin

        // --------------------------------------------------------
        // Read Python-generated vectors
        // --------------------------------------------------------

        $readmemh("input_vectors.mem", input_vectors);
        $readmemh(
            "expected_df2t_unfolded.mem",
            expected_vectors
        );

        errors = 0;

        // --------------------------------------------------------
        // Initial values
        // --------------------------------------------------------

        x0_in    = 16'sd0;
        x1_in    = 16'sd0;
        valid_in = 1'b0;
        rst      = 1'b1;

        // --------------------------------------------------------
        // Reset
        // --------------------------------------------------------

        repeat (2) @(posedge clk);

        rst = 1'b0;

        // --------------------------------------------------------
        // Process 1000 samples
        //
        // 2 samples are supplied per clock transaction:
        //
        //     x[0], x[1]
        //     x[2], x[3]
        //     ...
        //     x[998], x[999]
        //
        // Therefore:
        //
        //     1000 / 2 = 500 transactions
        // --------------------------------------------------------

        for (i = 0; i < 1000; i = i + 2) begin

            // ----------------------------------------------------
            // Apply inputs before rising edge
            // ----------------------------------------------------

            @(negedge clk);

            x0_in    = input_vectors[i];
            x1_in    = input_vectors[i + 1];
            valid_in = 1'b1;

            // ----------------------------------------------------
            // DUT captures the input pair
            // ----------------------------------------------------

            @(posedge clk);

            // Allow nonblocking assignments to update
            #1;

            // ----------------------------------------------------
            // Check valid signal
            // ----------------------------------------------------

            if (valid_out !== 1'b1) begin

                $display(
                    "ERROR: valid_out = 0 for pair starting at sample %0d",
                    i
                );

                errors = errors + 1;

            end
            else begin

                // ------------------------------------------------
                // Check y[n]
                // ------------------------------------------------

                if (y0_out !== expected_vectors[i]) begin

                    $display(
                        "ERROR Y0: sample=%0d  expected=%0d  actual=%0d",
                        i,
                        expected_vectors[i],
                        y0_out
                    );

                    errors = errors + 1;

                end

                // ------------------------------------------------
                // Check y[n+1]
                // ------------------------------------------------

                if (y1_out !== expected_vectors[i + 1]) begin

                    $display(
                        "ERROR Y1: sample=%0d  expected=%0d  actual=%0d",
                        i + 1,
                        expected_vectors[i + 1],
                        y1_out
                    );

                    errors = errors + 1;

                end

            end

            // ----------------------------------------------------
            // Deassert valid before next transaction
            // ----------------------------------------------------

            @(negedge clk);

            valid_in = 1'b0;

        end

        // --------------------------------------------------------
        // Final result
        // --------------------------------------------------------

        $display("");
        $display("==============================================");
        $display("DF-II-T 2-Sample Unfolded Verification");
        $display("==============================================");

        if (errors == 0) begin

            $display(
                "PASS: All 1000 samples matched!"
            );

        end
        else begin

            $display(
                "FAIL: %0d mismatches detected.",
                errors
            );

        end

        $display("==============================================");
        $display("");

        $finish;

    end

endmodule