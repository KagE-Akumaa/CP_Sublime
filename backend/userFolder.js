import process from "process";

const userFolder = process.argv[2] || process.cwd(); // fallback to current folder
export default userFolder;

