const ProblemName = (req, res, next) => {
  let { name } = req.body;

  // toLowerCase() gives a new string
  let newName = name.toLowerCase();

  newName = newName.replaceAll(".", "");
  newName = newName.replaceAll(" ", "_");

  newName += ".cpp";
  req.body.name = newName;
  console.log("Normalized filename:", newName);
  next();
};

export default ProblemName;
