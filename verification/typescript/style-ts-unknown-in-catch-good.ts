try {
  JSON.parse("{");
} catch (error) {
  if (error instanceof Error) {
    console.log(error.message);
  }
}
