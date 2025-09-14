import express from "express";
import cors from "cors";
import fs from "fs";
import path from "path";
import ProblemName from "./middlewares/problem_name.js";
import fileWindow from "./fileInWindow.js";
import TestFilter from "./middlewares/tests_filter.js";
import File_layout from "./Layout.js";

const app = express();
const PORT = 10043;

// Middlewares
app.use(cors());
app.use(express.json());
// To filter problem name
app.use(ProblemName);
// To filter test cases
app.use(TestFilter);

// Get the current user folder passed from Sublime
const userFolder = process.argv[2]; // e.g., "/home/akumaa/Desktop/test/d"

// Ensure the folder exists
if (!fs.existsSync(userFolder)) {
  fs.mkdirSync(userFolder, { recursive: true });
}
console.log(userFolder);
app.post("/", (req, res) => {
  // Extract problem data from request
  const { name, url, memoryLimit, timeLimit, tests } = req.body;

  // Check if the main .cpp file exists
  const cppFilePath = path.join(userFolder, name);
  if (!fs.existsSync(cppFilePath)) {
    fs.writeFileSync(cppFilePath, "", "utf-8");
  }
  console.log(cppFilePath);
  // Write input and output files in the same folder
  const inputPath = path.join(userFolder, "input.txt");
  const outputPath = path.join(userFolder, "output.txt");
  fs.writeFileSync(inputPath, tests.input, "utf-8");
  fs.writeFileSync(outputPath, tests.output, "utf-8");
  console.log(inputPath);
  console.log(outputPath);

  // Open the CPP file in Sublime
  fileWindow(cppFilePath);
    console.log(cppFilePath);

  // Configure the layout for the files (3-way view)
  File_layout(cppFilePath, inputPath, outputPath);
  console.log(inputPath);
  console.log(outputPath);


  res.status(200).json({ message: "Problem received successfully!" });
});

app.listen(PORT, () => {
  console.log(`server is listening at PORT ${PORT}`);
});

// Handle process termination gracefully
process.on("SIGTERM", () => {
  console.log("Server shutting down...");
  process.exit(0);
});

process.on("SIGINT", () => {
  console.log("Server interrupted (Ctrl+C)...");
  process.exit(0);
});
