import type {ReactNode} from 'react';
import { useState } from 'react'; // Import useState
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';

import { Chatbot } from '@site/src/components/AskAIButton'; // Import Chatbot

import styles from './index.module.css';

function HomepageHeader({ onChatbotOpen }) { // Accept onChatbotOpen prop
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/foundations-of-physical-ai">
            Start Reading
          </Link>
          <button
            className="button button--secondary button--lg"
            onClick={onChatbotOpen} // Call onChatbotOpen on click
            style={{ marginLeft: '10px' }} // Add some spacing
          >
            Ask the AI
          </button>
        </div>
      </div>
    </header>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  const [showChatbot, setShowChatbot] = useState(false); // State for chatbot visibility

  const handleChatbotOpen = () => {
    setShowChatbot(true);
  };

  const handleChatbotClose = () => {
    setShowChatbot(false);
  };

  return (
    <Layout
      title="Home"
      description="A short, clean, AI-native textbook with a built-in RAG chatbot, focused on Physical AI and Humanoid Robotics.">
      <HomepageHeader onChatbotOpen={handleChatbotOpen} /> {/* Pass handler to header */}
      <main>
        {/* <HomepageFeatures /> */}
        {showChatbot && (
          <Chatbot onClose={handleChatbotClose} /> // Conditionally render Chatbot
        )}
      </main>
    </Layout>
  );
}

