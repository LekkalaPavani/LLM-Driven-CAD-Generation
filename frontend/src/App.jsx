import { useState } from "react";

import API from "./api";
import STLViewer from "./STLViewer";

import {
  Container,
  Typography,
  TextField,
  Button,
  Paper,
  Box,
  CircularProgress,
  Alert,
} from "@mui/material";

import DownloadIcon from "@mui/icons-material/Download";


function App() {

  const [prompt, setPrompt] = useState("");

  const [loading, setLoading] = useState(false);

  const [response, setResponse] = useState(null);

  const [error, setError] = useState("");

  const [page, setPage] = useState(1);

  // GENERATE CAD

  const generateCAD = async () => {

    if (!prompt.trim()) {
      setError("Please enter CAD prompt");
      return;
    }

    try {
      setLoading(true);
      setError("");
      const res = await API.post(
        "/generate-cad",
        {
          prompt: prompt,
        }
      );

      if (res.data.success) {
        setResponse(res.data);
        // Navigate to preview page
        setPage(2);

      } else {

        setError(
          res.data.error ||
          "CAD generation failed"
        );
      }

    } catch (err) {

      setError(
        err.response?.data?.error ||
        "Backend connection failed"
      );

    } finally {

      setLoading(false);
    }
  };

  // PAGE 1

  if (page === 1) {

    return (
      <Box
        sx={{
          minHeight: "100vh",
          backgroundColor: "#f5f5f5",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          px: 2,
        }}
      >
        <Container maxWidth="sm">

          <Paper
            elevation={8}
            sx={{
              p: 5,
              borderRadius: 5,
              textAlign: "center",
              backgroundColor: "white",
              borderTop:
                "8px solid #004F52",
            }}
          >

            <Typography
              variant="h4"
              fontWeight="bold"
              sx={{
                color: "#004F52",
                mb: 2,
              }}
            >
              LLM Driven CAD Generator
            </Typography>
            <TextField
              fullWidth
              multiline
              rows={5}
              placeholder="Example: Create a box with length 50 width 30 height 20"
              value={prompt}
              onChange={(e) =>
                setPrompt(e.target.value)
              }
              variant="outlined"
              sx={{
                backgroundColor: "#f5f5f5",
                borderRadius: 2,

                "& .MuiOutlinedInput-root": {

                  "& fieldset": {
                    borderColor: "#cccccc",
                  },

                  "&:hover fieldset": {
                    borderColor: "#cccccc",
                  },

                  "&.Mui-focused fieldset": {
                    borderColor: "#cccccc",
                    boxShadow: "none",
                  },
                },
              }}
            />
            {error && (

              <Alert
                severity="error"
                sx={{
                  mt: 3,
                  textAlign: "left",
                }}
              >
                {error}
              </Alert>

            )}

            <Button
              fullWidth
              variant="contained"
              size="large"
              onClick={generateCAD}
              disabled={loading}
              sx={{
                mt: 4,
                py: 1.5,
                borderRadius: 3,
                fontSize: "16px",
                fontWeight: "bold",
                backgroundColor: "#004F52",

                "&:hover": {
                  backgroundColor: "#006E74",
                },
                "&.Mui-disabled": {
                  backgroundColor: "#00796B",
                  color: "white",
                  opacity: 0.9,
                },
              }}
            >

              {loading ? (

                <Box
                  display="flex"
                  flexDirection="row"
                  alignItems="center"
                  gap={2}
                >

                  <CircularProgress
                    size={24}
                    sx={{ color: "white" }}
                  />

                  <Typography
                    sx={{
                      color: "white",
                      fontWeight: "bold",
                    }}
                  >
                    Generating...
                  </Typography>

                </Box>

              ) : (

                "Generate CAD"

              )}

            </Button>

          </Paper>

        </Container>

      </Box>
    );
  }

  // PAGE 2

  return (

    <Box
      sx={{
        minHeight: "100vh",
        backgroundColor: "#f5f5f5",
        py: 4,
      }}
    >

      <Container maxWidth="lg">

        <Paper
          elevation={4}
          sx={{
            p: 3,
            borderRadius: 4,
            borderTop: "6px solid #004F52",
            mb: 2,
          }}
        >

          <Typography
            variant="h4"
            fontWeight="bold"
            sx={{
              color: "#004F52",
              mb: 3,
            }}
          >
            3D Model Preview
          </Typography>

          {response?.files?.stl_file ? (

            <STLViewer
              stlUrl={`http://127.0.0.1:8000/outputs/${response.files.stl_file}`}
            />

          ) : (

            <Alert severity="error">

              STL preview unavailable

            </Alert>

          )}

        </Paper>
        <Paper
          elevation={4}
          sx={{
            p: 3,
            borderRadius: 4,
            borderTop: "6px solid #004F52",

          }}
        >
          <Typography
            variant="h6"
            fontWeight="bold"
            sx={{
              color: "#004F52",
              mb: 3,
            }}
          >
            Download Files
          </Typography>

          <Box
            display="flex"

            gap={3}
            flexWrap="wrap"
            marginRight={5}
          >
            <Button
              variant="contained"
              endIcon={<DownloadIcon />}
              component="a"
              href={`http://127.0.0.1:8000/download/stl?path=outputs/${response.files.stl_file}`}
              download
              sx={{
                backgroundColor: "#004F52",
                marginRight: 5,

                "&:hover": {
                  backgroundColor: "#006E74",
                },
              }}
            >
              Download STL
            </Button>

            <Button
              variant="contained"
              endIcon={<DownloadIcon />}
              component="a"
              href={`http://127.0.0.1:8000/download/script?path=generated_scripts/${response.files.cad_script}`}
              download
              sx={{
                backgroundColor: "#004F52",
                marginRight: 5,

                "&:hover": {
                  backgroundColor: "#006E74",
                },
              }}
            >
              Download Script
            </Button>

            <Button
              variant="outlined"
              onClick={() => {
                setPage(1);
                setResponse(null);
                setPrompt("");

              }}
              sx={{
                borderColor: "#004F52",
                color: "#004F52",
              }}
            >
              Generate Another
            </Button>

          </Box>

        </Paper>

      </Container>

    </Box>
  );
}

export default App;