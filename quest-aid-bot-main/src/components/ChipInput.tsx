import { useState } from "react";
import { X, Info } from "lucide-react";

interface ChipInputProps {
  values: string[];
  onChange: (values: string[]) => void;
  placeholder?: string;
}

export const ChipInput = ({ values, onChange, placeholder }: ChipInputProps) => {
  const [input, setInput] = useState("");

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter" && input.trim()) {
      e.preventDefault();
      if (!values.includes(input.trim())) {
        onChange([...values, input.trim()]);
      }
      setInput("");
    } else if (e.key === "Backspace" && !input && values.length > 0) {
      onChange(values.slice(0, -1));
    }
  };

  const removeValue = (index: number) => {
    onChange(values.filter((_, i) => i !== index));
  };

  const handleAddClick = () => {
    if (input.trim()) {
      if (!values.includes(input.trim())) {
        onChange([...values, input.trim()]);
      }
      setInput("");
    }
  };

  return (
    <div>
      <div className="border-2 border-input rounded-lg p-3 focus-within:border-primary focus-within:ring-2 focus-within:ring-primary/20 transition-smooth">
        <div className="flex flex-wrap gap-2 mb-2">
          {values.map((value, index) => (
            <span
              key={index}
              className="inline-flex items-center gap-1 px-3 py-1 bg-primary/10 text-primary rounded-full text-sm font-medium"
            >
              {value}
              <button
                onClick={() => removeValue(index)}
                className="hover:bg-primary/20 rounded-full p-0.5 transition-smooth"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            </span>
          ))}
        </div>
        <div className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder={values.length === 0 ? placeholder : ""}
            className="flex-1 outline-none bg-transparent"
          />
          {input.trim() && (
            <button
              onClick={handleAddClick}
              className="px-3 py-1 bg-primary text-white rounded text-sm font-medium hover:bg-primary/90 transition-colors"
            >
              Add
            </button>
          )}
        </div>
      </div>
      {values.length === 0 && (
        <div className="flex items-center gap-2 mt-2 text-sm text-muted-foreground">
          <Info className="w-4 h-4" />
          <span>Type a topic and press <kbd className="px-2 py-1 bg-muted rounded font-mono text-xs">Enter</kbd> or click Add</span>
        </div>
      )}
    </div>
  );
};
