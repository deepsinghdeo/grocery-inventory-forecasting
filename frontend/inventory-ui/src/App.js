import React, { useState } from "react";
import Login from "./pages/Login";
import Predict from "./pages/Predict";

function App() {
  const [user, setUser] = useState(null);

  return (
    <>
      {user ? <Predict /> : <Login onLogin={setUser} />}
    </>
  );
}

export default App;
