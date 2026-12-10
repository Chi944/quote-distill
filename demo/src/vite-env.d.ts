/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Where the model folders live when not next to the page, e.g. https://huggingface.co/<repo>/resolve/main/ */
  readonly VITE_MODEL_BASE?: string;
  /** The tagger's folder under that base (default "tagger"), e.g. "v4/tagger" */
  readonly VITE_TAGGER_PATH?: string;
  /** The generative model's folder under that base (default "generative"), e.g. "v2/generative" */
  readonly VITE_GENERATIVE_PATH?: string;
}
