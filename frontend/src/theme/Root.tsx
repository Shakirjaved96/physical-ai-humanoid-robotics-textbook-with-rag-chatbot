import React from 'react';
import AskAIButton from '../components/AskAIButton';

// Default implementation, that you can customize
export default function Root({children}) {
  return (
    <>
      {children}
      <AskAIButton />
    </>
  );
}
