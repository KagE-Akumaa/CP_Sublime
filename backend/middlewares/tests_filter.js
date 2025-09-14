const TestFilter = (req, res, next) => {
  const { tests } = req.body;

  const allInput = tests.map((t) => t.input).join("\n");
  const allOutput = tests.map((t) => t.output).join("\n");

  req.body.tests.input = allInput;
  req.body.tests.output = allOutput;

  next();
};

export default TestFilter;
