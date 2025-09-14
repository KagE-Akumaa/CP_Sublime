import { exec } from "child_process";

const File_layout = (cppFile, inputFile, outputFile) => {
  exec(
    `subl --command "open_cp_layout {\\"cpp_file\\": \\"${cppFile}\\", \\"input_file\\": \\"${inputFile}\\", \\"output_file\\": \\"${outputFile}\\"}"`,
    (err, stdout, stderr) => {
      if (err) {
        console.error("Failed to run Sublime command:", err);
      }
    },
  );
};
export default File_layout;
