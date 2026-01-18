// calvinandhobbes.jsx
export const command = `
  # Get the most recently added comic
  COMIC_PATH=$(find ~/Pictures/CalvinAndHobbes -type f \\( -iname "*.jpg" -o -iname "*.png" -o -iname "*.gif" \\) -print0 | xargs -0 ls -t | head -n 1)
  
  if [ -z "\$COMIC_PATH" ]; then
    echo "ERROR: No comics found"
    exit 1
  fi
  
  # Get file extension
  EXT="\${COMIC_PATH##*.}"
  EXT_LOWER=$(echo "\$EXT" | tr '[:upper:]' '[:lower:]')
  
  # Determine MIME type
  case "\$EXT_LOWER" in
    jpg|jpeg) MIME="image/jpeg" ;;
    png) MIME="image/png" ;;
    gif) MIME="image/gif" ;;
    *) MIME="image/jpeg" ;;
  esac
  
  # Output base64 with MIME type
  echo "\$MIME"
  base64 -i "\$COMIC_PATH"
`;

export const refreshFrequency = 86400000; // Once per day

export const className = `
  top: 20px;
  left: 20px;
  width: 600px;
  font-family: 'Helvetica Neue', sans-serif;
  
  img {
    max-width: 100%;
    height: auto;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    border-radius: 8px;
    background: white;
    padding: 10px;
  }
  
  .error {
    color: #ff6b6b;
    font-size: 14px;
    padding: 20px;
    background: rgba(255,107,107,0.1);
    border-radius: 8px;
  }
`;

export const render = ({ output, error }) => {
  if (error) {
    return <div className="error">Error: {error.message}</div>;
  }
  
  if (!output || output.includes("ERROR:")) {
    return (
      <div className="error">
        No comics found in ~/Pictures/CalvinAndHobbes
        <br />
        <small>Add some comic images to that folder</small>
      </div>
    );
  }
  
  const lines = output.trim().split('\n');
  const mimeType = lines[0];
  const base64Data = lines.slice(1).join('');
  
  return (
    <div>
      <img src={`data:${mimeType};base64,${base64Data}`} alt="Calvin and Hobbes" />
    </div>
  );
};