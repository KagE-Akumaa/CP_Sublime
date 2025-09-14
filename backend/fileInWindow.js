// This will open the .cpp file in the current sublime window

import { exec } from "node:child_process";
// Will have the name of the file to be opened
const fileWindow = (name) => {
  exec(`subl -a "${name}"`, (err) => {
    if (err) {
      console.error("Failed to open file in Sublime:", err);
    }
  });
};

export default fileWindow;
