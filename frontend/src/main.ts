import MyComponent from "./MyComponent.svelte";
import { Streamlit, withStreamlitConnection } from "streamlit-component-lib";

const WrappedComponent = withStreamlitConnection(MyComponent);

const app = new WrappedComponent({
  target: document.body
});

export default app;