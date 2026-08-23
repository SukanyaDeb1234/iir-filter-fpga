`timescale 1ns / 1ps

module iir_tb;

    // --------------------------------------------------
    // Clock and reset
    // --------------------------------------------------

    reg clk;
    reg rst;

    // --------------------------------------------------
    // Input and output
    // --------------------------------------------------

    reg  signed [15:0] x_in;
    wire signed [15:0] y_out;

    // --------------------------------------------------
    // Instantiate DUT
    // --------------------------------------------------

    iir_df1 dut (
        .clk   (clk),
        .rst   (rst),
        .x_in  (x_in),
        .y_out (y_out)
    );

    // --------------------------------------------------
    // Clock: 10 ns period = 100 MHz
    // --------------------------------------------------

    initial begin
        clk = 1'b0;
        forever #5 clk = ~clk;
    end

    // --------------------------------------------------
    // Test-vector memories
    // --------------------------------------------------

    reg signed [15:0] input_vectors [0:999];
    reg signed [15:0] expected_vectors [0:999];

    integer i;
    integer errors;

    // --------------------------------------------------
    // Main test
    // --------------------------------------------------

    initial begin

        // Load Python-generated vectors
       $readmemh("input_vectors.mem", input_vectors);
       $readmemh("expected_output.mem", expected_vectors);
        errors = 0;

        // Initial values
        x_in = 16'sd0;
        rst  = 1'b1;

        // Hold reset for two clock cycles
        #20;

        rst = 1'b0;

        // Apply test vectors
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

        if (errors == 0) begin
            $display("----------------------------------------");
            $display("PASS: All 1000 samples matched!");
            $display("----------------------------------------");
        end
        else begin
            $display("----------------------------------------");
            $display("FAIL: %0d samples mismatched.", errors);
            $display("----------------------------------------");
        end

        $finish;

    end

endmodule
