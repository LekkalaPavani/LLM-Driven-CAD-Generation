import { Canvas } from "@react-three/fiber";
import { OrbitControls, Stage } from "@react-three/drei";
import { STLLoader } from "three-stdlib";
import { useLoader } from "@react-three/fiber";
import { Suspense, Component } from "react";

// Error boundary to catch useLoader failures
class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError() {
    return { hasError: true };
  }

  render() {
    if (this.state.hasError) {
      return (
        <div style={{ color: "red", padding: "16px" }}>
          Failed to load STL file. Please try regenerating.
        </div>
      );
    }
    return this.props.children;
  }
}

function STLModel({ url }) {
  const geometry = useLoader(STLLoader, url);
  return (
    <mesh geometry={geometry}>
      <meshStandardMaterial color="orange" />
    </mesh>
  );
}

function STLViewer({ stlUrl }) {
  if (!stlUrl) return null;

  return (
    <ErrorBoundary key={stlUrl}>
      <div style={{ width: "100%", height: "500px" }}>
        <Canvas camera={{ position: [0, 0, 100] }}>
          <ambientLight intensity={0.5} />
          <directionalLight position={[10, 10, 10]} />
          <Suspense fallback={null}>
            <Stage>
              <STLModel url={stlUrl} />
            </Stage>
          </Suspense>
          <OrbitControls />
        </Canvas>
      </div>
    </ErrorBoundary>
  );
}

export default STLViewer;